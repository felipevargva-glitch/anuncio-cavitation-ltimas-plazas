import cv2,numpy as np
from clean import mask_of, Y0, Y1
D=np.ones((13,13),np.uint8)
def bandmask(f): return cv2.dilate(mask_of(f),D)>0
def fill(bands,masks,i,W=75):
    """bands: list of band images, masks: list bool; fill masked pixels of i from nearest unmasked frame in time"""
    out=bands[i].copy(); need=masks[i].copy()
    for d in range(1,W+1):
        if not need.any(): break
        for j in (i-d,i+d):
            if 0<=j<len(bands):
                ok=need & ~masks[j]
                if ok.any(): out[ok]=bands[j][ok]; need&=~ok
    if need.any():
        out=cv2.inpaint(out,(need*255).astype(np.uint8),5,cv2.INPAINT_TELEA)
    return out
