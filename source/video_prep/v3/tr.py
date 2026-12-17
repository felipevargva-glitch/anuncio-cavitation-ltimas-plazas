import json,sys
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8",cpu_threads=4)
out={}
for f in sys.argv[1:]:
    import numpy as np,subprocess as sp
    au=np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,info=m.transcribe(au,word_timestamps=True,vad_filter=False,beam_size=5)
    L=[]
    for s in segs:
        L.append(dict(s=s.start,e=s.end,t=s.text,w=[(w.start,w.end,w.word) for w in s.words]))
        print(f,round(s.start,2),round(s.end,2),s.text,flush=True)
    out[f]=dict(lang=info.language,segs=L)
json.dump(out,open("tr3.json","w"),ensure_ascii=False,indent=1)
