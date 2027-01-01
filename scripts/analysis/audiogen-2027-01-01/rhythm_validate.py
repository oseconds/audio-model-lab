from pathlib import Path
import json,wave,itertools
import os
import numpy as np
from scipy import signal,ndimage
R=Path(__file__).resolve().parent
OUT=Path(os.environ.get("ANALYSIS_OUT","audiogen-analysis-output")) / "rhythm"
OUT.mkdir(parents=True,exist_ok=True)
S=Path(os.environ.get('AUDIO_ROOT',str(R.parent/'AudioGen-Extend-Study-work')))
F={'O':S/'original.wav',**{k:S/'extensions'/(k+'.wav') for k in 'ABC'}}
rng=np.random.default_rng(71942)
DT=.005
def match(a,b,tol=.03):
 i=j=n=0
 while i<len(a) and j<len(b):
  if abs(a[i]-b[j])<=tol:n+=1;i+=1;j+=1
  elif a[i]<b[j]:i+=1
  else:j+=1
 return 2*n/(len(a)+len(b)) if len(a)+len(b) else 0
def ev(v):
 v=ndimage.median_filter(v,size=3)
 m=np.median(v);d=np.median(abs(v-m))
 p,_=signal.find_peaks(v,height=max(m+3*d,.08*v.max()),prominence=max(1.5*d,.05*v.max()),distance=12)
 return p[(p>=20)&(p<len(v)-20)]*DT
def features(p,channel):
 with wave.open(str(p)) as w:
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)/32768
 x=signal.resample_poly(x,1,2,axis=0)
 m=(x[:,0]+x[:,1])/2
 if channel=='mid':
  f,t,z=signal.stft(m,fs=24000,nperseg=1024,noverlap=904)
  mag=abs(z)
 else:
  f,t,z=signal.stft(x.T,fs=24000,nperseg=1024,noverlap=904)
  mag=np.sqrt((abs(z)**2).mean(axis=0))
 mask=(f>=2000)&(f<8000)
 flux=np.maximum(np.diff(np.log1p(mag[mask]*1500),axis=1),0).sum(axis=0)
 return ev(flux)
out={}
for ch in ['mid','stereo']:
 e={k:features(v,ch) for k,v in F.items()}
 res={'event_counts':{k:len(v) for k,v in e.items()},'pairs':{},'grid':{}}
 for k,v in e.items():
  step=60/160/4
  z=np.mean(np.exp(2j*np.pi*v/step))
  res['grid'][k]={'sixteenth_phase_concentration':round(float(abs(z)),3),
                  'mean_phase_ms':round(float(np.angle(z)/(2*np.pi)*step*1000),1)}
 for a,b in [('O','A'),('O','B'),('O','C'),('A','B'),('A','C'),('B','C')]:
  x,y=e[a],e[b]
  actual=match(x,y)
  shifts=rng.uniform(.1,23.9,300)
  shuffled=[match(x,np.sort((y+t)%24)) for t in shifts]
  bar=1.5
  ids=np.minimum((y/bar).astype(int),15);phase=y-ids*bar
  perm=[match(x,np.sort(rng.permutation(16)[ids]*bar+phase)) for _ in range(300)]
  res['pairs'][a+b]={'f1_30ms':round(actual,3),'f1_10ms':round(match(x,y,.01),3),
                     'random_shift_mean':round(float(np.mean(shuffled)),3),
                     'random_shift_p95':round(float(np.quantile(shuffled,.95)),3),
                     'bar_shuffle_mean':round(float(np.mean(perm)),3),
                     'bar_shuffle_p95':round(float(np.quantile(perm,.95)),3)}
 res['tail_head_6s']={}
 for k in 'ABC':
  a=e['O'][(e['O']>=18.1)&(e['O']<23.9)]-18
  b=e[k][(e[k]>=.1)&(e[k]<5.9)]
  bar=1.5;ids=np.minimum((b/bar).astype(int),3);phase=b-ids*bar
  perm=[match(a,np.sort(rng.permutation(4)[ids]*bar+phase)) for _ in range(300)]
  res['tail_head_6s'][k]={'counts':[len(a),len(b)],'f1_30ms':round(match(a,b),3),
                          'bar_shuffle_mean':round(float(np.mean(perm)),3)}
 res['onset_times_seconds']={k:np.round(v,4).tolist() for k,v in e.items()}
 out[ch]=res
(OUT/'validation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
