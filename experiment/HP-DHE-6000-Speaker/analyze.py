import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, hilbert
from scipy.ndimage import binary_erosion


WAV_PATH = "Record-7.wav"
TONE_HZ, TONE_BW = 22500, 100
WINDOW_MS = 20
EDGE_TRIM_MS = 35         
BOOT_BLOCK_MS = 20
N_BOOT = 2000

PHASES = [
    ("Radio FULL volume",        (1.2, 17.0),  (8.0, 14.0)),
    ("Radio LOWER volume",       (29.0, 57.5), (36.0, 42.0)),
    ("Speaker ONLY (radio off)", (62.0, 72.0), (64.0, 70.0)),
]

fs, data = wavfile.read(WAV_PATH)
if np.issubdtype(data.dtype, np.signedinteger):
    FS = float(np.iinfo(data.dtype).max + 1)
elif np.issubdtype(data.dtype, np.unsignedinteger):
    FS = float((np.iinfo(data.dtype).max + 1) / 2.0)
else:
    FS = 1.0

if data.ndim > 1:
    data = data.mean(axis=1)
x = data.astype(np.float64)
x -= x.mean()
t = np.arange(len(x)) / fs

win_n = max(1, int(fs * WINDOW_MS / 1000))
k = np.ones(win_n) / win_n
sos_t = butter(4, [TONE_HZ - TONE_BW, TONE_HZ + TONE_BW], btype="bandpass", fs=fs, output="sos")
tone_lin = np.convolve(np.abs(hilbert(sosfiltfilt(sos_t, x))), k, mode="same")

sos_a = butter(4, [300, 3500], btype="bandpass", fs=fs, output="sos")
ya = sosfiltfilt(sos_a, x)
aud_lin = np.sqrt(np.convolve(ya ** 2, k, mode="same") + 1e-18)

tone_db = 20 * np.log10(tone_lin / FS + 1e-12)
aud_db = 20 * np.log10(aud_lin / FS + 1e-12)

trim_n = int(fs * EDGE_TRIM_MS / 1000)
se = np.ones(2 * trim_n + 1, dtype=bool)


def phase_masks(a, b):
    s = slice(int(a * fs), int(b * fs))
    p10, p90 = np.percentile(tone_db[s], [10, 90])
    thr_db = 0.5 * (p10 + p90)
    on = tone_db[s] > thr_db
    ON = binary_erosion(on, structure=se)
    OFF = binary_erosion(~on, structure=se)
    return s, ON, OFF


def delta_db_ci(a, b, seed=42):
    s, ON, OFF = phase_masks(a, b)
    y_seg = ya[s]

    blk = max(1, int(fs * BOOT_BLOCK_MS / 1000))
    y_on, y_off = y_seg[ON], y_seg[OFF]
    p_on_b = np.mean(y_on[:(len(y_on) // blk) * blk].reshape(-1, blk) ** 2, axis=1)
    p_off_b = np.mean(y_off[:(len(y_off) // blk) * blk].reshape(-1, blk) ** 2, axis=1)

  
    p_on_med = np.median(p_on_b) + 1e-18
    p_off_med = np.median(p_off_b) + 1e-18
    d_est = 10 * np.log10(p_on_med / p_off_med)
    off_lvl = 10 * np.log10(p_off_med) - 20 * np.log10(FS)

    rng = np.random.default_rng(seed)
    b_on = np.median(rng.choice(p_on_b, size=(N_BOOT, len(p_on_b)), replace=True), axis=1) + 1e-18
    b_off = np.median(rng.choice(p_off_b, size=(N_BOOT, len(p_off_b)), replace=True), axis=1) + 1e-18
    lo, hi = np.percentile(10 * np.log10(b_on / b_off), [2.5, 97.5])
    return d_est, lo, hi, off_lvl, s, OFF


fig, axes = plt.subplots(2, 3, figsize=(14.4, 7.0))
radio_off_floor = None

for j, (name, (a, b), (w0, w1)) in enumerate(PHASES):
    d, lo, hi, off_lvl, s, OFF = delta_db_ci(a, b)
    print(f"{name:26s} | Δ = {d:+.2f} dB | 95% CI [{lo:+.2f}, {hi:+.2f}] | key-up floor = {off_lvl:.1f} dBFS")
    if j == 2:
        radio_off_floor = off_lvl

    m = (t >= w0) & (t <= w1)
    off_ref = np.median(aud_db[s][OFF])

    ax = axes[0, j]
    ax.plot(t[m], tone_db[m], color="#7c2d12", lw=1.1)
    ax.set_ylim(-100, 0)
    ax.set_title(
        f"{name}\nΔ(key-down − key-up) = {d:+.1f} dB  95% CI [{lo:+.1f}, {hi:+.1f}]",
        fontsize=10, fontweight="bold"
    )
    if j == 0:
        ax.set_ylabel("Recorded keyed tone\n(timing ref., dBFS)")
    ax.grid(alpha=.3)

    ax = axes[1, j]
    ax.plot(t[m], aud_db[m] - off_ref, color="#0f172a", lw=1.2)
    ax.fill_between(
        t[m], 0, aud_db[m] - off_ref,
        where=(aud_db[m] - off_ref > 0), color="#2563eb", alpha=.18
    )
    ax.axhline(0, color="#64748b", ls="--", lw=.8)
    ax.set_ylim(-6, 8)
    ax.set_xlabel("Time (s)")
    if j == 0:
        ax.set_ylabel("300–3500 Hz RMS vs key-up (dB)")
    ax.text(
        0.025, 0.06, f"Key-up floor: {off_lvl:.0f} dBFS",
        transform=ax.transAxes, fontsize=8.5, va="bottom", zorder=5,
        bbox=dict(facecolor="white", alpha=0.9, edgecolor="#cbd5e1", boxstyle="round,pad=0.25")
    )
    ax.grid(alpha=.3)

fig.suptitle(
    "Class-D PC Speaker VHF Leakage — Three-Phase Control Recording (Keyed 22.5 kHz Tone, 8 WPM 'SOS')",
    fontsize=12.2, fontweight="bold"
)
fig.text(
    0.5, 0.012,
    f"Metrics use median 20 ms block power excluding ±{EDGE_TRIM_MS} ms around keying edges (bootstrap 95% CI; AGC off). "
    f"Radio-off control shows no sustained audio-band\nenergy above the {radio_off_floor:.0f} dBFS floor even at closer mic proximity "
    "(only transient edge key-clicks; plots show representative 6 s windows).",
    ha="center", va="bottom", fontsize=8.4, style="italic", color="#334155"
)

plt.tight_layout(rect=[0, 0.07, 1, 0.94])
plt.savefig("pc_speaker_phases_final.png", dpi=240, facecolor="white")
plt.show()
