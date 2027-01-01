"""Analyze and join the original plus three Sound extension clips without fades."""
from pathlib import Path
import os
import hashlib
import json
import subprocess
import wave
import numpy as np
from scipy import signal

ROOT = Path(os.environ["AUDIO_ROOT"]).resolve()
OUT = Path(os.environ.get("ANALYSIS_OUT", "audiogen-analysis-output")) / "extension"
OUT.mkdir(parents=True, exist_ok=True)
SR = 48000

def read(path):
    with wave.open(str(path), "rb") as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (SR, 2, 2)
        raw = w.readframes(w.getnframes())
    return raw, np.frombuffer(raw, "<i2").reshape(-1, 2).astype(float)/32768

def rms(x):
    return float(np.sqrt(np.mean(x*x)))

def db(x):
    return round(float(20*np.log10(max(float(x), 1e-10))), 2)

def cosine(a, b):
    return float(np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b)))

def features(x):
    f, p = signal.welch(x, fs=SR, nperseg=min(16384, len(x)), axis=0)
    p = p.mean(axis=1)
    peaks, _ = signal.find_peaks(p, distance=4)
    peaks = sorted(peaks, key=lambda i:p[i], reverse=True)[:3]
    names = ["C","Db","D","Eb","E","F","Gb","G","Ab","A","Bb","B"]
    def note(hz):
        m = int(round(69+12*np.log2(hz/440)))
        return names[m%12]+str(m//12-1)
    return dict(rms_dbfs=db(rms(x)), centroid_hz=round(float(np.dot(f,p)/p.sum())),
                below_120hz_pct=round(float(100*p[f<120].sum()/p.sum()),1),
                strongest_peaks=[f"{f[i]:.1f} Hz {note(f[i])}" for i in peaks])

original_raw, original = read(ROOT/"original.wav")
assert len(original)==24*SR
takes = {}
report = {"original_tail_0_5s":features(original[-SR//2:]), "extensions":{}, "pairwise":{}}
labels = {"A":"Repeat", "B":"Continue", "C":"Waltz"}
for k in "ABC":
    raw, x = read(ROOT/"extensions"/(k+".wav"))
    assert len(x)==24*SR
    takes[k] = x
    jump = x[0]-original[-1]
    local_delta = np.diff(np.concatenate([original[-SR//10:],x[:SR//10]]),axis=0)
    local_delta = np.delete(local_delta, SR//10-1, axis=0)
    report["extensions"][k] = {
        "full":features(x), "first_0_5s":features(x[:SR//2]),
        "quarter_rms_dbfs":[db(rms(y)) for y in np.array_split(x,4)],
        "sample_jump_max_dbfs":db(np.max(np.abs(jump))),
        "nearby_sample_delta_p95_dbfs":db(np.percentile(np.abs(local_delta),95)),
        "raw_wav_sha256":hashlib.sha256((ROOT/"extensions"/(k+".wav")).read_bytes()).hexdigest()}
    path = OUT/f"AudioGen-Extend-{k}-{labels[k]}.wav"
    with wave.open(str(path),"wb") as w:
        w.setparams((2,2,SR,0,"NONE","not compressed"))
        w.writeframes(original_raw)
        w.writeframes(raw)
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(path),"-codec:a","libmp3lame",
                    "-q:a","2",str(path.with_suffix(".mp3"))],check=True)
for a,b in [("A","B"),("A","C"),("B","C")]:
    report["pairwise"][a+b] = {
        "waveform_cosine":round(cosine(takes[a],takes[b]),4),
        "first_50ms_cosine":round(cosine(takes[a][:SR//20],takes[b][:SR//20]),4),
        "six_second_blocks":[round(cosine(x,y),4) for x,y in zip(np.array_split(takes[a],4),np.array_split(takes[b],4))]}
(OUT/"measurements.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
