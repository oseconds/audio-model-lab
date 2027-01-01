from pathlib import Path
import json, wave, os
import numpy as np
from scipy import signal, ndimage

ROOT=Path(__file__).resolve().parent
OUT=Path(os.environ.get("ANALYSIS_OUT","audiogen-analysis-output")) / "rhythm"
OUT.mkdir(parents=True,exist_ok=True)
SOURCE=Path(os.environ.get('AUDIO_ROOT',str(ROOT.parent/'AudioGen-Extend-Study-work')))
FILES={'O':SOURCE/'original.wav',**{k:SOURCE/'extensions'/(k+'.wav') for k in 'ABC'}}
FS=24000
HOP=240
DT=HOP/FS
BANDS=[(40,120),(120,500),(500,2000),(2000,10000)]
BANDNAMES=['bass','lowmid','mid','high']

def rms(x):return np.sqrt(np.mean(x*x))
def cosine(a,b):
 d=np.sqrt(np.sum(a*a)*np.sum(b*b))
 return float(np.sum(a*b)/d) if d else 0.
def corr(a,b):
 return float(np.corrcoef(a,b)[0,1]) if np.std(a)>1e-12 and np.std(b)>1e-12 else 0.
def events(env):
 # Exclude transform edge effects and use a robust per-clip threshold.
 sm=ndimage.median_filter(env,size=3)
 med=np.median(sm);mad=np.median(np.abs(sm-med))
 threshold=max(med+3*mad,0.08*np.max(sm))
 inds,_=signal.find_peaks(sm,height=threshold,prominence=max(1.5*mad,0.05*np.max(sm)),distance=6)
 return inds[(inds>=10)&(inds<len(env)-10)]*DT

def match(a,b,tol=.03):
 # Maximum one-to-one temporal match for sorted onsets.
 i=j=n=0
 while i<len(a) and j<len(b):
  if abs(a[i]-b[j])<=tol:n+=1;i+=1;j+=1
  elif a[i]<b[j]:i+=1
  else:j+=1
 return n,2*n/(len(a)+len(b)) if len(a)+len(b) else 0.

def periodic(env):
 e=env-np.mean(env)
 ac=signal.correlate(e,e,mode='full',method='fft')[len(e)-1:]
 if ac[0]==0:return {}
 ac=ac/ac[0]
 lo,hi=round(.20/DT),round(1.5/DT)
 pk,_=signal.find_peaks(ac[lo:hi+1],distance=4)
 pk=sorted(pk+lo,key=lambda i:ac[i],reverse=True)[:4]
 return {'at_160beat':round(float(ac[round(.375/DT)]),3),
         'at_160eighth':round(float(ac[round(.1875/DT)]),3),
         'peaks_lag_sec_strength':[(round(float(i*DT),3),round(float(ac[i]),3)) for i in pk]}

def extract(path):
 with wave.open(str(path),'rb') as w:
  sr=w.getframerate();assert sr==48000 and w.getnchannels()==2 and w.getsampwidth()==2
  x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)/32768
 y=signal.resample_poly(x,1,2,axis=0)
 m=(y[:,0]+y[:,1])/2;s=(y[:,0]-y[:,1])/2
 f,t,zm=signal.stft(m,fs=FS,nperseg=2048,noverlap=2048-HOP,boundary='zeros')
 _,_,zs=signal.stft(s,fs=FS,nperseg=2048,noverlap=2048-HOP,boundary='zeros')
 pm=abs(zm)**2;ps=abs(zs)**2
 summary={'stereo_rms_dbfs':round(float(20*np.log10(rms(y))),2),
          'mid_rms_dbfs':round(float(20*np.log10(rms(m))),2),
          'side_energy_pct':round(float(100*np.sum(s*s)/(np.sum(s*s)+np.sum(m*m))),2),
          'bands':{}}
 out={}
 for band,(lo,hi) in zip(BANDNAMES,BANDS):
  mask=(f>=lo)&(f<hi)
  mp=pm[mask].sum();sp=ps[mask].sum()
  summary['bands'][band]={'stereo_energy_pct':round(float(100*(mp+sp)/(pm.sum()+ps.sum())),4),
                        'mid_retained_pct':round(float(100*mp/(mp+sp)),2) if mp+sp else 0}
 for channel,p in [('mid',pm),('stereo',pm+ps)]:
  mag=np.sqrt(p)
  h=ndimage.median_filter(mag,size=(1,17),mode='nearest')
  q=ndimage.median_filter(mag,size=(17,1),mode='nearest')
  perc=mag*(q*q/(h*h+q*q+1e-20))
  for typ,ma in [('raw',mag),('perc',perc)]:
   for band,limits in [('all',(40,10000)),*zip(BANDNAMES,BANDS)]:
    mask=(f>=limits[0])&(f<limits[1])
    spec=np.log1p(ma[mask]*1500)
    flux=np.maximum(np.diff(spec,axis=1),0).sum(axis=0)
    out[(channel,typ,band)]=flux
 return summary,out

summaries={};features={}
for k,p in FILES.items():summaries[k],features[k]=extract(p)
report={'settings':{'sample_rate':FS,'nfft':2048,'hop':HOP,'dt':DT,'hpss_median':17,
                    'onset_tolerance_seconds':.03,'event_detection':'3-frame median; height=max(median+3MAD, 8% max); prominence=max(1.5MAD, 5% max); distance 60ms; omit 100ms edges'},
        'summaries':summaries,'pairs':{},'tail_head':{},'periodicity':{}}
for ch in ['mid','stereo']:
 for typ,band in [('raw','high'),('perc','all'),('perc','high'),('raw','bass')]:
  feat=(ch,typ,band);fkey='/'.join(feat)
  report['pairs'][fkey]={}
  for a,b in [('O','A'),('O','B'),('O','C'),('A','B'),('A','C'),('B','C')]:
   x,y=features[a][feat],features[b][feat]
   ea,eb=events(x),events(y);n,f=match(ea,eb)
   report['pairs'][fkey][a+b]={'corr':round(corr(x,y),3),'onsets':[len(ea),len(eb)],'matches_30ms':n,'f1':round(f,3)}
  report['tail_head'][fkey]={}
  for b in 'ABC':
   x=features['O'][feat][-round(6/DT):];y=features[b][feat][:round(6/DT)]
   # use 6s segment onsets relative to their starts
   ea,eb=events(x),events(y);n,f=match(ea,eb)
   report['tail_head'][fkey][b]={'corr':round(corr(x,y),3),'onsets':[len(ea),len(eb)],'matches_30ms':n,'f1':round(f,3)}
  report['periodicity'][fkey]={k:periodic(features[k][feat]) for k in FILES}
(OUT/'results.json').write_text(json.dumps(report,indent=2)+'\n')
print('SUMMARY',json.dumps(summaries))
for fkey in ['mid/perc/all','stereo/perc/all','mid/raw/high','stereo/raw/high','mid/perc/high','stereo/perc/high','mid/raw/bass']:
 print('\n',fkey, json.dumps(report['pairs'][fkey]),'tail/head',json.dumps(report['tail_head'][fkey]))
print('\nPERIODICITY mid/perc/all',json.dumps(report['periodicity']['mid/perc/all']))
