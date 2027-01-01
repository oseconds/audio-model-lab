# AudioGen replay scripts

These scripts reproduce the music, extension and rhythm measurements using the original authorized stereo PCM16 WAVs at 48 kHz. The source audio and signed continuation state are not distributed. MP3 listening copies are unsuitable for sample-level verification.

Install Python 3, NumPy, SciPy and Matplotlib. The music and extension scripts also require FFmpeg with libmp3lame. Set ANALYSIS_OUT to a local output directory outside the checkout. The music and extension scripts render local audition files as well as measurements.

For the music comparison, AUDIO_ROOT must contain originals/A1.wav, B1.wav, C1.wav, A2.wav, B2.wav and C2.wav.

~~~sh
export ANALYSIS_OUT=/path/to/local/analysis-output
AUDIO_ROOT=/path/to/music-study python scripts/analysis/audiogen-2027-01-01/compare_music.py
~~~

For the extension and rhythm studies, AUDIO_ROOT must contain original.wav and extensions/A.wav, B.wav and C.wav. The original is the music A2 take. Check hashes against the data folder before comparing results.

~~~sh
export AUDIO_ROOT=/path/to/extension-study
python scripts/analysis/audiogen-2027-01-01/compare_extension.py
python scripts/analysis/audiogen-2027-01-01/rhythm_validate.py
python scripts/analysis/audiogen-2027-01-01/rhythm_features.py
python scripts/analysis/audiogen-2027-01-01/rhythm_band_waveform.py
python scripts/analysis/audiogen-2027-01-01/rhythm_plot.py
~~~

The validation script uses a fixed random seed for the null comparisons. The plot shows candidate spectral-flux peaks. It does not label drum hits. SFX metrics and the duration-check record are retained as session snapshots; the original SFX analysis script and the duration-check invocation were not retained.
