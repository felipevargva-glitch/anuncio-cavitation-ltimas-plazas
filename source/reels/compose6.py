import cv2, numpy as np, subprocess, sys, os
from clean import clean, mask_of, apply_mask
V2='../v2/'
FPS=30; import json
SEGS=json.load(open('seg6.json'))
SEG=[tuple(x) for x in SEGS['seg']]
TOTAL=SEGS['total']; N=int(round(TOTAL*FPS))
Y,X=np.mgrid[0:1920,0:1080]
_d=np.sqrt(((X-540)/540.)**2+((Y-960)/960.)**2)
BG=(np.array([17,20,28],np.float32)+np.array([20,26,38],np.float32)*np.clip(1-_d,0,1)[...,None]).astype(np.uint8)
class Reader:
    def __init__(s,path,start):
        s.cap=cv2.VideoCapture(path); s.cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(start*FPS))); s.last=None
    def read(s):
        ok,f=s.cap.read()
        if ok:
            if f.shape[0]<f.shape[1]:
                c=BG.copy(); y=(1920-f.shape[0])//2; c[y:y+f.shape[0]]=f; f=c
            elif f.shape[:2]!=(1920,1080): f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
            s.last=f
        return s.last.copy()
def zoom(f,sc,cx=540,cy=960):
    if abs(sc-1)<1e-4: return f
    M=np.float32([[sc,0,cx-sc*cx],[0,sc,cy-sc*cy]])
    return cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def card_frame(bg,fg,p):
    # fg as rounded card scaled/rotated over darkened blurred bg
    b=(bg*0.35).astype(np.uint8)
    sc=0.55+0.45*p; rot=-7*(1-p)
    w,h=int(1080*sc),int(1920*sc)
    card=cv2.resize(fg,(w,h)); r=int(60*(1-p))+2; bw=int(14*(1-p))
    mask=np.zeros((h,w),np.uint8); cv2.rectangle(mask,(r,0),(w-r,h),255,-1); cv2.rectangle(mask,(0,r),(w,h-r),255,-1)
    for cx,cy in [(r,r),(w-r,r),(r,h-r),(w-r,h-r)]: cv2.circle(mask,(cx,cy),r,255,-1)
    if bw>0:
        inner=cv2.erode(mask,np.ones((bw*2+1,bw*2+1),np.uint8)); card[(mask>0)&(inner==0)]=(245,245,245)
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,1.0); M[0,2]+=540-w/2; M[1,2]+=960-h/2
    cw=cv2.warpAffine(card,M,(1080,1920)); mw=cv2.warpAffine(mask,M,(1080,1920)).astype(np.float32)[...,None]/255
    sh=cv2.GaussianBlur(cv2.warpAffine(mask,M+np.float32([[0,0,0],[0,0,24]]),(1080,1920)).astype(np.float32),(0,0),25)[...,None]/255
    b=(b*(1-0.5*sh)).astype(np.float32)
    return (b*(1-mw)+cw*mw).astype(np.uint8)
def zoomc(f,sc,dx=0,dy=0):
    M=np.float32([[sc,0,540-sc*540+dx],[0,sc,960-sc*960+dy]])
    return cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def eout(x): x=min(max(x,0),1); return 1-(1-x)**3
def transition(kind,prev,cur,i):
    if kind=='flash':
        n=9
        if i>=n: return cur
        z=zoomc(cur,1.18-0.18*eout(i/n)); w=max(0,0.95-i/5)
        return cv2.addWeighted(z,1-w,np.full_like(z,(235,245,255)),w,0)
    if kind=='push':
        n=9
        if i>=n: return cur
        p=eout((i+1)/n); off=int(1920*p); out=np.empty_like(cur)
        out[:1920-off]=prev[off:]; out[1920-off:]=cur[:off]; return out
    if kind=='punch':
        n=10
        if i>=n: return cur
        p=eout(i/n); a=(1-p)
        return zoomc(cur,1.0+0.28*a,dx=18*a*np.sin(i*2.7),dy=14*a*np.cos(i*3.1))
    if kind=='rgb':
        n=8
        if i>=n: return cur
        a=1-i/n; d=int(34*a); z=zoomc(cur,1.0+0.08*a); out=z.copy()
        out[:,:,2]=np.roll(z[:,:,2],d,1); out[:,:,0]=np.roll(z[:,:,0],-d,1)
        if i<3: out=cv2.addWeighted(out,0.7,np.roll(prev,int(60*a),0),0.3,0)
        return out
    if kind=='fadein':
        n=10; return (cur*ease(i/n)).astype(np.uint8) if i<n else cur
    if kind=='flash':
        n=12
        if i>=n: return cur
        z=zoom(cur,1.12-0.12*ease(i/n)); w=max(0,1-i/6)
        return cv2.addWeighted(z,1-w,np.full_like(z,255),w,0)
    if kind=='blackin':
        n=12
        return (zoom(cur,1.1-0.1*ease(i/n))*ease((i+1)/n)).astype(np.uint8) if i<n else cur
    if kind=='cutzoom':
        n=9
        return zoom(cur,1.08-0.08*ease(i/n)) if i<n else cur
    if kind=='whip':
        n=10
        if i>=n: return cur
        p=ease((i+1)/n); off=int(1080*p)
        canvas=np.zeros_like(cur); canvas[:, :1080-off]=prev[:, off:]; canvas[:, 1080-off:]=cur[:, :off]
        k=int(1+120*np.sin(np.pi*p)); return cv2.blur(canvas,(k,1))
    if kind=='card':
        n=20
        if i>=n: return cur
        return card_frame(prev,cur,ease((i+1)/n))
    if kind=='dip':
        n=14
        if i>=n: return cur
        p=i/n
        if p<0.5: return (zoom(prev,1+0.15*p*2)*(1-p*2)).astype(np.uint8)
        return (zoom(cur,1.15-0.15*(p-0.5)*2)*((p-0.5)*2)).astype(np.uint8)
    return cur
def premasks():
    cap=cv2.VideoCapture('../v3/cons.mov'); out=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        out.append(np.packbits(mask_of(f)>0))
    return out
MASKS=None
def frames(only=None):
    global MASKS
    if MASKS is None: MASKS=premasks()
    prev=None
    for si,(name,t0,dur,path,ss,cl,tr) in enumerate(SEG):
        n0=int(round(t0*FPS)); n1=int(round((t0+dur)*FPS)) if si<len(SEG)-1 else N
        rd=Reader(path,ss)
        for n in range(n0,n1):
            f=rd.read()
            if cl:
                k=n-n0+int(round(ss*FPS)); u=np.zeros(240*1080,bool)
                for j in range(max(0,k-4),min(len(MASKS),k+5)): u|=np.unpackbits(MASKS[j])[:240*1080].astype(bool)
                f=apply_mask(f,(u.reshape(240,1080)*255).astype(np.uint8))
            loc=(n-n0)/max(1,(n1-n0))
            f=fx(f,n)
            if name=='E': f=(f*0.78).astype(np.uint8)
            if prev is not None or tr=='fadein': f2=transition(tr,prev if prev is not None else f,f,n-n0)
            else: f2=f
            yield n,f2
            last=f
        prev=last
EV=[]
for e in json.load(open('ev6.json')):
    if not EV or e-EV[-1]>0.3: EV.append(e)
CUTT=[x[1] for x in SEG]
LY,LX=np.mgrid[0:480,0:270].astype(np.float32)
def leak(t,k):
    r=np.random.RandomState(k); cx=r.uniform(-40,310)+90*t; cy=r.uniform(0,480)-60*t
    g=np.exp(-(((LX-cx)/110)**2+((LY-cy)/170)**2))
    col=np.array([60,150,255],np.float32) if k%2 else np.array([90,175,255],np.float32)
    return cv2.resize(g,(1080,1920),interpolation=cv2.INTER_CUBIC)[...,None]*col
def fx(f,n):
    T=n/FPS
    # punch zoom + micro shake on each new caption
    pe=[T-e for e in EV if 0<=T-e<0.45]
    if pe and T>2.4:
        d=pe[-1]; a=np.exp(-d/0.11)
        f=zoomc(f,1.0+0.05*a,dx=7*a*np.sin(n*2.3),dy=6*a*np.cos(n*1.9))
    # light leak around cuts
    for k,ct in enumerate(CUTT):
        d=T-ct
        if -0.25<d<0.9:
            I=0.42*np.exp(-((d-0.12)/0.3)**2)
            L=leak(d,k)*I; ff=f.astype(np.float32)
            f=np.clip(255-(255-ff)*(255-L)/255,0,255).astype(np.uint8)
    return f
def overlay(f,n):
    ov=cv2.imread(f'frames6/{n:05d}.png',cv2.IMREAD_UNCHANGED)
    if ov is None: return f
    a=ov[...,3:4].astype(np.float32)/255
    return (f*(1-a)+ov[...,:3]*a).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='preview':
        want=set(int(float(x)*FPS) for x in sys.argv[2:])
        for n,f in frames():
            if n in want: cv2.imwrite(f'pv_{n}.png',overlay(f,n))
            if n>max(want): break
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i','mix6.m4a',
      '-map','0:v','-map','1:a','-t',str(TOTAL),'-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/bodyshape_ear_candle_reel_60s_fx_1080.mp4'],stdin=subprocess.PIPE)
    for n,f in frames():
        p.stdin.write(overlay(f,n).tobytes())
    p.stdin.close(); p.wait(); print('done')
