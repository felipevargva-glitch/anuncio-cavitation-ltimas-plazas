import sys,subprocess,numpy as np,os
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,info=m.transcribe(a,beam_size=5,vad_filter=False)
    print('==',os.path.basename(f),info.language)
    for s in segs: print(f'{s.start:.1f}-{s.end:.1f} {s.text}')
