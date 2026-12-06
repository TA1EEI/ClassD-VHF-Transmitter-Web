# Experiment: HP DHE-6000 Desktop Speaker (Three-Phase Control)

This directory contains the raw recording and analysis script for the desktop Class-D VHF leakage control test using an **HP DHE-6000** PC speaker.

## Contents

- `Record-7.wav` — Continuous three-phase raw recording (AGC disabled):
  1. `1.2–17.0 s`: VHF receiver at **full volume**
  2. `29.0–57.5 s`: VHF receiver at **lower volume**
  3. `62.0–72.0 s`: **Speaker only** (radio off, closer mic proximity)
- `analyze.py` — Reproduces the three-phase plot and bootstrap 95% CI metrics.
- `pc_speaker_phases_final.png` — Generated output figure.

Radio-off control remains near the −70 dBFS floor (+0.3 dB, ≈−81.5 dBFS excess power — >50 dB below the demodulated radio signal) even at closer mic proximity (only transient edge key-clicks; plots show representative 6 s windows



## Reproduction

```bash
pip install numpy scipy matplotlib
python analyze.py

