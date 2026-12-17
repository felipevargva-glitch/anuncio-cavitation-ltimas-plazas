import cv2,numpy as np,sys
Y0,Y1=1230,1470
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))
def mask_of(f):
    r=f[Y0:Y1]
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,K)
    m=((th>28)&(g>170)).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]>60: keep[lab==i]=255
    return keep
def apply_mask(f,keep):
    keep=cv2.dilate(keep,np.ones((11,11),np.uint8))
    r=cv2.inpaint(f[Y0:Y1],keep,7,cv2.INPAINT_TELEA).astype(np.float32)
    m=cv2.GaussianBlur(keep.astype(np.float32)/255,(0,0),3)[...,None]
    r+=np.random.normal(0,3.2,r.shape[:2]).astype(np.float32)[...,None]*m
    f[Y0:Y1]=np.clip(r,0,255).astype(np.uint8)
    return f
def clean(f):
    r=f[Y0:Y1]
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,K)
    m=((th>28)&(g>170)).astype(np.uint8)*255
    # keep only text-like rows: dilate horizontally to join letters, drop tiny specks
    m=cv2.dilate(m,np.ones((7,7),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]>60: keep[lab==i]=255
    keep=cv2.dilate(keep,np.ones((9,9),np.uint8))
    f[Y0:Y1]=cv2.inpaint(r,keep,7,cv2.INPAINT_TELEA)
    return f,keep
if __name__=='__main__':
    for t in sys.argv[1:]:
        cap=cv2.VideoCapture('base.mp4');cap.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000);ok,f=cap.read()
        o=f.copy();c,k=clean(f)
        cv2.imwrite(f'cl_{t}.png',np.vstack([o[Y0-40:Y1+40],c[Y0-40:Y1+40]]))
