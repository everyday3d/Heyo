"""Heyo's send sound: an airy rising swoosh, made from scratch (breath-like noise through a narrow filter that sweeps
upward, with a soft attack and a quick fade; no tone). Writes Heyo/media/send.ogg.
py tools/build_heyo_send_sound.py   (needs numpy and soundfile)"""
import os
import numpy as np
import soundfile as sf

SR = 44100
length = 0.34
n = int(SR * length)
t = np.arange(n) / SR
rng = np.random.default_rng(11)
noise = rng.standard_normal(n)

# a narrow band-pass whose centre sweeps up fast (like a quick breath upward)
sweep = np.clip(t / 0.22, 0, 1)
centre = 700 * (6200 / 700) ** (sweep ** 1.4)        # 700 Hz -> 6.2 kHz, exponential, so it sounds like a steady rise
q = 4.5
low = band = 0.0
out = np.zeros(n)
for i in range(n):
    f = 2 * np.sin(np.pi * min(centre[i], 9000) / SR)
    low += f * band
    high = noise[i] - low - band / q
    band += f * high
    out[i] = band

# soft swell to a peak around 0.13 s, then a quick fade
env = (1 - np.exp(-t / 0.035)) * np.exp(-np.maximum(0, t - 0.07) * 11.0)
buf = out * env
# a little extra air on top that follows the sweep
air = np.diff(noise, prepend=0.0) * 0.25 * env * sweep
buf = buf / max(1e-9, np.abs(buf).max()) + 0.18 * air / max(1e-9, np.abs(air).max())
buf /= max(1e-9, np.abs(buf).max()) / 0.65
# a tiny bright tick as the sweep lands, like a message being let go
tick_at = int(SR * 0.215)
tt = np.arange(int(SR * 0.05)) / SR
tick = np.sin(2 * np.pi * 3600 * tt) * np.exp(-tt * 140.0) * 0.28
buf[tick_at:tick_at + len(tick)] += tick[: n - tick_at]
fade = int(SR * 0.04)
buf[-fade:] *= np.linspace(1, 0, fade)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, "Heyo", "media", "send.ogg")
sf.write(path, buf.astype(np.float32), SR, format="OGG", subtype="VORBIS")
print("wrote", path, os.path.getsize(path), "bytes,", round(n / SR, 2), "s")
