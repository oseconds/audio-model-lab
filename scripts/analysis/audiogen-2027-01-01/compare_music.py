"""Analyze and assemble the six original Sound takes. Requires numpy, scipy, matplotlib and ffmpeg."""
from pathlib import Path
import os
import csv
import json
import subprocess
import wave
import numpy as np
from scipy import signal
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(os.environ["AUDIO_ROOT"]).resolve()
OUT = Path(os.environ.get("ANALYSIS_OUT", "audiogen-analysis-output")) / "music"
OUT.mkdir(parents=True, exist_ok=True)
LABELS = ["A1", "B1", "C1", "A2", "B2", "C2"]
rows, blocks, envelopes = [], [], []

def db(value):
    return float(20 * np.log10(max(float(value), 1e-10)))

def note_name(hz):
    if hz <= 0:
        return ""
    midi = int(round(69 + 12 * np.log2(hz / 440)))
    return ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"][midi % 12] + str(midi // 12 - 1)

for i, label in enumerate(LABELS):
    with wave.open(str(ROOT / "originals" / (label + ".wav")), "rb") as w:
        sr, channels, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
        assert (sr, channels, width) == (48000, 2, 2)
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 2).astype(float) / 32768
    assert len(x) == 24 * sr
    rms = np.sqrt(np.mean(x*x))
    peak = np.max(np.abs(x))
    gain = min(10**(-20/20) / rms, 10**(-1/20) / peak) if rms and peak else 1
    blocks.append(np.clip(np.round(x * gain * 32768), -32768, 32767).astype("<i2").tobytes())
    envelope = np.sqrt(np.mean(x.reshape(-1, int(sr*0.1), 2)**2, axis=(1, 2)))
    envelopes.append(20 * np.log10(np.maximum(envelope, 1e-8)))
    quarters = [db(np.sqrt(np.mean(q*q))) for q in np.array_split(x, 4)]
    y = signal.resample_poly(x, 1, 2, axis=0)
    fs = sr // 2
    f, t, z = signal.stft(y.T, fs=fs, nperseg=2048, noverlap=1808, boundary="zeros")
    power = (abs(z)**2).mean(axis=0)
    ps = power.mean(axis=1)
    centroid = (f * ps).sum() / ps.sum()
    sub_pct = 100 * ps[f < 120].sum() / ps.sum()
    high_pct = 100 * ps[f >= 2000].sum() / ps.sum()
    flux = np.maximum(np.diff(np.log1p(np.sqrt(power)*1500), axis=1), 0).sum(axis=0)
    flux -= flux.mean()
    ac = signal.correlate(flux, flux, mode="full", method="fft")[len(flux)-1:]
    ac /= ac[0]
    hop = 240 / fs
    lo, hi = int(60/220/hop), int(60/55/hop)
    peaks, _ = signal.find_peaks(ac[lo:hi+1], distance=8)
    lags = sorted(peaks+lo, key=lambda k: ac[k], reverse=True)[:3]
    tempos = " | ".join(f"{60/(k*hop):.1f} ({ac[k]:.2f})" for k in lags)
    f2, p2 = signal.welch(x, fs=sr, nperseg=16384, axis=0)
    p2 = p2.mean(axis=1)
    pk, _ = signal.find_peaks(p2, distance=4)
    pk = sorted(pk, key=lambda k: p2[k], reverse=True)[:3]
    notes = " | ".join(f"{f2[k]:.1f} Hz {note_name(f2[k])}" for k in pk)
    rows.append(dict(take=label, seed=71941+i//3, start_seconds=i*26,
                     raw_rms_dbfs=round(db(rms),1), raw_peak_dbfs=round(db(peak),1),
                     gain_db=round(db(gain),1), centroid_hz=round(float(centroid)),
                     below_120hz_pct=round(float(sub_pct),1), above_2khz_pct=round(float(high_pct),1),
                     stereo_correlation=round(float(np.corrcoef(x.T)[0,1]),2),
                     quarter_1_dbfs=round(quarters[0],1), quarter_2_dbfs=round(quarters[1],1),
                     quarter_3_dbfs=round(quarters[2],1), quarter_4_dbfs=round(quarters[3],1),
                     flux_autocorrelation_at_160bpm=round(float(ac[round((60/160)/hop)]),2),
                     exploratory_tempo_candidates=tempos, strongest_spectral_peaks=notes))

with (OUT/"measurements.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

with wave.open(str(OUT/"AudioGen-Music-Comparison.wav"), "wb") as w:
    w.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    for i, b in enumerate(blocks):
        if i:
            w.writeframes(bytes(2 * 48000 * 2 * 2))
        w.writeframes(b)

subprocess.run(["ffmpeg","-v","error","-y","-i",str(OUT/"AudioGen-Music-Comparison.wav"),
                "-codec:a","libmp3lame","-q:a","2",str(OUT/"AudioGen-Music-Comparison.mp3")], check=True)

fig, axes = plt.subplots(3, 2, figsize=(11, 8), sharex=True, sharey=True, constrained_layout=True)
for i, label in enumerate(LABELS):
    ax = axes[i%3, i//3]
    ax.plot((np.arange(len(envelopes[i]))+0.5)/10, envelopes[i], linewidth=1, color=["#305e89","#96582c","#526f46"][i%3])
    for s in (6,12,18):
        ax.axvline(s, color="#aaa", linewidth=0.7, linestyle="--")
    ax.set_title(label + "  |  raw stereo RMS", loc="left", fontsize=11)
    ax.set_xlim(0,24)
    ax.set_ylim(-85,0)
    ax.grid(axis="y", alpha=0.2)
    ax.set_xticks([0,6,12,18,24])
    if i%3 == 2:
        ax.set_xlabel("Time (s)")
    if i//3 == 0:
        ax.set_ylabel("dBFS")
fig.suptitle("Original takes: 100 ms RMS envelopes", fontsize=14)
fig.savefig(OUT/"AudioGen-Music-Envelopes.png", dpi=150)
plt.close(fig)
print(json.dumps(rows, indent=2))
