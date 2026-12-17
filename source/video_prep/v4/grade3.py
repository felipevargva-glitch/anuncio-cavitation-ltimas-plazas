import cv2,numpy as np,subprocess as sp,sys
def reader(path,w,h,extra=''):
    vf=f"scale={w}:{h}:flags=lanczos,fps=30,unsharp=5:5:0.6:5:5:0"+extra
    p=sp.Popen(['ffmpeg','-v','error','-i',path,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    while True:
        b=p.stdout.read(w*h*3)
        if len(b)<w*h*3: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
def stats(frames):
    L=[cv2.cvtColor(f,cv2.COLOR_BGR2LAB).reshape(-1,3)[::7].astype(np.float64) for f in frames]
    a=np.concatenate(L); return a.mean(0),a.std(0)
# reference: consultation, exclude subtitle band
ref=[]
for i,f in enumerate(reader('cons.mov',1080,1920)):
    if i%30==0: ref.append(np.vstack([f[:1200],f[1500:]]))
RM,RS=stats(ref)
print('ref',RM,RS)
vig=None
def grade(path,out,w,h,k=0.85):
    global vig
    fr=[f for i,f in enumerate(reader(path,w,h)) if i%30==0]
    M,S=stats(fr)
    sc=np.clip(1+k*(RS/S-1),0.8,1.3)
    km=np.array([0.55,0.8,0.8])
    lut=[np.clip((np.arange(256)-M[c])*sc[c]+M[c]+km[c]*(RM[c]-M[c]),0,255).astype(np.uint8) for c in range(3)]
    Y,X=np.mgrid[0:h,0:w]; d=np.sqrt(((X-w/2)/(w/2))**2+((Y-h/2)/(h/2))**2)
    v=(1-0.22*np.clip(d-0.35,0,1)**1.6)[...,None].astype(np.float32)
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','30','-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',out],stdin=sp.PIPE)
    n=0
    for f in reader(path,w,h):
        lab=cv2.cvtColor(f,cv2.COLOR_BGR2LAB)
        for c in range(3): lab[...,c]=cv2.LUT(lab[...,c],lut[c])
        g=cv2.cvtColor(lab,cv2.COLOR_LAB2BGR).astype(np.float32)*v
        g+=np.random.normal(0,2.0,(h,w,1)).astype(np.float32)
        p.stdin.write(np.clip(g,0,255).astype(np.uint8).tobytes()); n+=1
    p.stdin.close(); p.wait(); print(out,n,M.round(1),S.round(1),sc.round(2))
for a in sys.argv[1:]:
    name,w,h=a.split(':'); grade(name+'.mp4','g'+name[1:]+'.mp4',int(w),int(h))
