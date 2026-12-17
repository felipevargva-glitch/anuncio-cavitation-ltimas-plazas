import cv2,subprocess,numpy as np
from clean import clean
F="audio.m4a"
N=1376
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-',
 '-i',F,'-framerate','30','-i','frames/%05d.png',
 '-filter_complex','[0:v][2:v]overlay=0:0,format=yuv420p[v];[1:a]apad[au]','-map','[v]','-map','[au]','-t','45.87',
 '-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-c:a','aac','-b:a','192k','-movflags','+faststart',
 '/home/user/bodyshape_ear_candle_reel_1080.mp4'],stdin=subprocess.PIPE)
cap=cv2.VideoCapture('base.mp4')
for i in range(N):
    ok,f=cap.read()
    if not ok: break
    if i/30<41.9: f,_=clean(f)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait();print('done',i)
