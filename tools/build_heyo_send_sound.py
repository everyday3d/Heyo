"""Heyo's send sound: a soft rising whoosh, in the spirit of a phone's message swoosh, made from scratch
(filtered noise with a sweeping centre, plus a faint airy tone). Writes Heyo/media/send.ogg.
py tools/build_heyo_send_sound.py   (needs numpy and soundfile)"""
import os
import numpy as np
import soundfile as sf

SR = 44100
length = 0.5
n = int(SR * length)
t = np.arange(n) / SR
rng = np.random.default_rng(7)
noise = rng.standard_normal(n)

# state-variable band-pass whose centre sweeps up and then eases off
centre = 500 + 3300 * np.sin(np.minimum(1.0, t / 0.34) * np.pi / 2) ** 2
q = 2.2
low = band = 0.0
out = np.zeros(n)
for i in range(n):
    f = 2 * np.sin(np.pi * centre[i] / SR)
    low += f * band
    high = noise[i] - low - band / q
    band += f * high
    out[i] = band

# swell in fast, then glide away
env = np.minimum(1.0, t / 0.07) ** 1.5 * np.exp(-((np.maximum(0, t - 0.12)) * 7.5))
whoosh = out * env
# a faint airy tone riding the sweep, so it reads as a soft "sent"
freq = 700 + 900 * np.minimum(1.0, t / 0.3)
tone = np.sin(2 * np.pi * np.cumsum(freq) / SR) * env * 0.5 * np.abs(whoosh).max()
buf = whoosh + tone
buf /= max(1e-9, np.abs(buf).max()) / 0.6
fade = int(SR * 0.05)
buf[-fade:] *= np.linspace(1, 0, fade)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, "Heyo", "media", "send.ogg")
sf.write(path, buf.astype(np.float32), SR, format="OGG", subtype="VORBIS")
print("wrote", path, os.path.getsize(path), "bytes,", round(n / SR, 2), "s")
