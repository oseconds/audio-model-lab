from pathlib import Path
import os,json,wave
import numpy as np
from scipy import signal

ROOT=Path(__file__).resolve().parent
OUT=Path(os.environ.get("ANALYSIS_OUT","audiogen-analysis-output")) / "rhythm"
OUT.mkdir(parents=True,exist_ok=True)
SRC=Path(os.environ.get('AUDIO_ROOT',str(ROOT.parent/'AudioGen-Extend-Study-work')))
files={'O':SRC/'original.wav',**{k:SRC/'extensions'/(k+'.wav') for k in 'ABC'}}
mid={}
for k,p in files.items():
 with wave.open(str(p)) as w:
  assert w.getframerate()==48000 and w.getnchannels()==2
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)/32768
 mid[k]=x.mean(axis=1)
def cosine(a,b):
 return float(np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b)))
out={}
for lo,hi in [(40,120),(120,500),(500,2000),(2000,8000)]:
 sos=signal.butter(4,[lo,hi],fs=48000,output='sos',btype='bandpass')
 z={k:signal.sosfiltfilt(sos,x)[960:-960] for k,x in mid.items()}
 out[f'{lo}-{hi}Hz']={a+b:round(cosine(z[a],z[b]),4) for a,b in [('O','A'),('O','B'),('O','C'),('A','B'),('A','C'),('B','C')]}
(OUT/'band_waveform.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
