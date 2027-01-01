from pathlib import Path
import os
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(os.environ.get("ANALYSIS_OUT","audiogen-analysis-output")) / "rhythm"
data=json.loads((root/'validation.json').read_text())['mid']['onset_times_seconds']
fig,ax=plt.subplots(figsize=(11,3.4),constrained_layout=True)
for t in np.arange(0,6.001,60/160/4):
 ax.axvline(t,color='#e7e7e7',lw=.55,zorder=0)
for t in np.arange(0,6.001,1.5):
 ax.axvline(t,color='#b0b0b0',lw=1.1,zorder=0)
for i,k in enumerate(['O','A','B','C']):
 times=np.array(data[k])
 times=times[(times>=18)&(times<24)]-18 if k=='O' else times[(times>=0)&(times<6)]
 ax.vlines(times,i-.26,i+.26,color=['#505050','#35678f','#5f819d','#9a4e31'][i],lw=1.5)
ax.set_yticks([0,1,2,3],['O  original 18–24 s','A  extension 0–6 s','B  extension 0–6 s','C  extension 0–6 s'])
ax.invert_yaxis()
ax.set_xlim(0,6);ax.set_ylim(3.6,-.6)
ax.set_xticks(np.arange(0,6.01,1.5));ax.set_xlabel('Time within the 6-second excerpt (s)')
ax.set_title('Mid signal, 2–8 kHz spectral-flux onset candidates')
ax.tick_params(axis='y',length=0)
for side in ['left','top','right']:ax.spines[side].set_visible(False)
fig.savefig(root/'AudioGen-Rhythm-Onsets.png',dpi=160)
