import subprocess,numpy as np,os,json
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
raw=subprocess.run(['ffmpeg','-v','error','-i','a.mp4','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
segs,info=m.transcribe(a,beam_size=5,word_timestamps=True)
out=[]
for s in segs:
    print(f'{s.start:.2f}-{s.end:.2f} {s.text}',flush=True)
    out.append({'s':s.start,'e':s.end,'t':s.text,'w':[(w.start,w.end,w.word) for w in s.words]})
json.dump(out,open('tr.json','w'))
