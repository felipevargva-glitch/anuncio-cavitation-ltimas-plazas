import cv2,numpy as np
Y0,Y1=1230,1470
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))
def mask_of(f,th_hi=24,g_lo=150):
    r=f[Y0:Y1]; g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY)
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,K)
    m=((th>th_hi)&(g>g_lo)).astype(np.uint8)*255
    # keep components in text-like rows only (connected text lines): close horizontally, filter by width
    cl=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,25),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cl)
    keep=np.zeros_like(m)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if w>60 and 12<h<80: keep[lab==i]=255
    keep&=cv2.dilate(m,np.ones((3,3),np.uint8))
    return keep
def apply_mask(f,keep):
    # include soft drop shadow: dilate a bit and shift down-right
    k=cv2.dilate(keep,np.ones((5,5),np.uint8))
    sh=np.roll(np.roll(k,3,0),2,1)
    k=cv2.max(k,sh)
    f[Y0:Y1]=cv2.inpaint(f[Y0:Y1],k,3,cv2.INPAINT_NS)
    return f
