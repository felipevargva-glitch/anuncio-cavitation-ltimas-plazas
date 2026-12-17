import cv2,numpy as np,subprocess as sp
cap=cv2.VideoCapture('a.mp4');W,H=512,910
cap.set(1,int(5.15*30));ok,ref=cap.read();cap.set(1,0)
feather=np.clip((150-np.arange(H))/30,0,1)[:,None,None].astype(np.float32)  # 1 at top until 120, 0 after 150
lm=np.zeros((H,W),np.uint8);cv2.circle(lm,(465,65),33,255,-1)
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i','a.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','10','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','ac.mp4'],stdin=sp.PIPE)
n=0;k=np.ones((7,7),np.uint8)
while True:
    ok,f=cap.read()
    if not ok:break
    if n/30<5.0:
        ff=f.astype(np.float32); rf=ref.astype(np.float32)
        g=np.median(rf[:220,8:110]/np.maximum(ff[:220,8:110],1),1)  # (220,3) per-row gain
        g=np.clip(g,1,3); fade=np.clip((220-np.arange(220))/40,0,1)[:,None]
        ff[:220]*= (1+(g-1)*fade)[:,None,:]
        f=(rf*feather+ff*(1-feather)).clip(0,255).astype(np.uint8)
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    m=np.zeros((H,W),np.uint8)
    band=((hsv[605:700,80:440,2]>170)&(hsv[605:700,80:440,1]<70)).astype(np.uint8)
    band=cv2.morphologyEx(band,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    ys,xs=np.where(band)
    if len(xs)>25:
        x0,x1=xs.min()+80-8,xs.max()+80+8
        r1=band[5:55].sum()>15; r2=band[55:95].sum()>15
        y0=605 if r1 else 652; y1=697 if r2 else 660
        cv2.rectangle(m,(int(x0),y0),(int(x1),y1),255,-1)
        last_m=(int(x0),y0,int(x1),y1); hold=4
    elif 'hold' in globals() and hold>0:
        x0,y0,x1,y1=last_m; cv2.rectangle(m,(x0,y0),(x1,y1),255,-1); hold-=1
    m=cv2.bitwise_or(m,lm)
    f=cv2.inpaint(f,m,5,cv2.INPAINT_NS)
    p.stdin.write(f.tobytes());n+=1
p.stdin.close();p.wait();print('frames',n)
