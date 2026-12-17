import cv2,numpy as np,subprocess as sp,json,sys
FPS=30; TOTAL=95.0; N=int(TOTAL*FPS); VEND=90.5
SRC='../v7/g2.mp4'
# camera "angles": (start, zoom, cy, transition)
CUTS=[(0,1.0,1370,'fadein'),(5.34,1.12,1370,'flash'),(13.52,1.0,1370,'rgb'),(19.72,1.18,1370,'punch'),(24.12,1.05,1370,'flash'),(31.94,1.15,1370,'rgb'),(41.04,1.0,1370,'punch'),(45.32,1.12,1370,'flash'),(52.18,1.0,1370,'rgb'),(58.5,1.15,1370,'punch'),(66.30,1.05,1370,'flash'),(70.20,1.18,1370,'rgb'),(76.16,1.0,1370,'punch'),(80.66,1.12,1370,'flash'),(86.98,1.2,1370,'rgb')]
EV=[]
for e in []:
    if not EV or e-EV[-1]>0.3: EV.append(e)
def zoomc(f,sc,cy=960,dx=0,dy=0):
    M=np.float32([[sc,0,540-sc*540+dx],[0,sc,cy-sc*cy+dy]])
    return cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def eout(x): x=min(max(x,0),1); return 1-(1-x)**3
LY,LX=np.mgrid[0:480,0:270].astype(np.float32)
def leak(t,k):
    r=np.random.RandomState(k+7); cx=r.uniform(-40,310)+90*t; cy=r.uniform(0,480)-60*t
    g=np.exp(-(((LX-cx)/110)**2+((LY-cy)/170)**2))
    col=np.array([60,150,255],np.float32) if k%2 else np.array([90,175,255],np.float32)
    return cv2.resize(g,(1080,1920),interpolation=cv2.INTER_CUBIC)[...,None]*col
def frames():
    cap=cv2.VideoCapture(SRC); last=None
    for n in range(N):
        T=n/FPS
        if T<VEND:
            ok,f=cap.read()
            if ok: last=f
            else: f=last
            k=max(i for i,c in enumerate(CUTS) if c[0]<=T+1e-6); c=CUTS[k]; lt=T-c[0]; i=int(round(lt*FPS))
            sc=c[1]; cy=c[2]; tr=c[3]
            # punch on captions
            pe=[T-e for e in EV if 0<=T-e<0.45]
            add=0;dx=dy=0
            if False:
                a=np.exp(-pe[-1]/0.11); add=0.04*a; dx=6*a*np.sin(n*2.3); dy=5*a*np.cos(n*1.9)
            if tr=='punch' and i<10:
                a=1-eout(i/10); add+=0.22*a
            if tr=='flash' and i<9: add+=0.15*(1-eout(i/9))
            g=zoomc(f,sc+add,cy,dx,dy)
            if tr=='flash' and i<9:
                w=max(0,0.95-i/5); g=cv2.addWeighted(g,1-w,np.full_like(g,(235,245,255)),w,0)
            if tr=='rgb' and i<8:
                a=1-i/8; d=int(34*a); o=g.copy(); o[:,:,2]=np.roll(g[:,:,2],d,1); o[:,:,0]=np.roll(g[:,:,0],-d,1); g=o
            if tr=='fadein' and i<12: g=(g*eout((i+1)/12)).astype(np.uint8)
            # leaks
            for kk,cc in enumerate(CUTS[1:]):
                d=T-cc[0]
                if -0.25<d<0.9:
                    I=0.42*np.exp(-((d-0.12)/0.3)**2); L=leak(d,kk)*I; ff=g.astype(np.float32)
                    g=np.clip(255-(255-ff)*(255-L)/255,0,255).astype(np.uint8)
            hold=g
        else:
            d=T-VEND; g=zoomc(last,1.12+0.03*d/4.5,cy=1370); g=(g*0.55).astype(np.uint8)
            if d<0.5:
                L=leak(d,3)*0.5*np.exp(-((d-0.12)/0.3)**2); ff=g.astype(np.float32); g=np.clip(255-(255-ff)*(255-L)/255,0,255).astype(np.uint8)
        yield n,g
def overlay(f,n):
    ov=cv2.imread(f'frames9/{n:05d}.png',cv2.IMREAD_UNCHANGED)
    a=ov[...,3:4].astype(np.float32)/255
    return (f*(1-a)+ov[...,:3]*a).astype(np.uint8)
if __name__=='__main__':
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','mix9.m4a','-map','0:v','-map','1:a','-t',str(TOTAL),
      '-c:v','libx264','-preset','medium','-crf','19','-maxrate','12M','-bufsize','24M','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/bodyshape_client_story_amanda_1080.mp4'],stdin=sp.PIPE)
    for n,f in frames(): p.stdin.write(overlay(f,n).tobytes())
    p.stdin.close(); p.wait(); print('done')
