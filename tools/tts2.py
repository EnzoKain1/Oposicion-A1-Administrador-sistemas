import wave, os, hashlib
from piper_tts import PiperVoice
exec(open(os.environ.get('SCRIPT','/home/claude/video/full.py')).read())
v=PiperVoice.load('/tmp/tts/vits-piper-es_ES-davefx-medium/es_ES-davefx-medium.onnx')
os.makedirs('aud2',exist_ok=True); n=0
for p in PARTS.values():
    for s in p:
        for t in [s['intro']]+[x for _,x in s['items']]:
            f='aud2/'+hashlib.md5(t.encode()).hexdigest()[:12]+'.wav'
            if os.path.exists(f): continue
            with wave.open(f,'wb') as w: v.synthesize_wav(t,w); n+=1
print('nuevos',n)
