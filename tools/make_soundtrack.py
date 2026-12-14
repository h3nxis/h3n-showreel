"""H3N showreel soundtrack — original 120 BPM electronic cue + sound design.
20.0 s, 48 kHz stereo. Everything is synthesized here (no sampled music).
Timeline: 10 bars of 2.0 s at 120 BPM.
  0-2   hook        Am
  2-6   chem        F, C
  6-10  code        G, Am
  10-12 collision   F -> G build
  12-14 H3N drop    C
  14-16 montage     G
  16-18 end card    F
  18-20 resolve     C
"""
import os
import numpy as np
from scipy import signal
import soundfile as sf

SR = 48000
DUR = 20.0
N = int(SR * DUR)
BPM = 120.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
STEP = BEAT / 4  # 16th = 0.125 s
rng = np.random.default_rng(20261214)
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "audio")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------- helpers
def hz(m):
    return 440.0 * 2.0 ** ((m - 69) / 12.0)

def norm(x, peak=0.9):
    m = np.max(np.abs(x))
    return x * (peak / m) if m > 1e-9 else x

def env_ad(n, a=0.003, d=0.15, r=0.0):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    if a > 0:
        e *= np.clip(t / a, 0, 1)
    if r > 0:
        e *= np.clip((n / SR - t) / r, 0, 1)
    return e

def pan(mono, p=0.0):
    th = (p + 1.0) * np.pi / 4.0
    return np.stack([mono * np.cos(th), mono * np.sin(th)], axis=1)

def lp(x, fc, order=2):
    sos = signal.butter(order, min(fc, SR * 0.45), btype="low", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0)

def hp(x, fc, order=2):
    sos = signal.butter(order, max(fc, 10.0), btype="high", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0)

def bp(x, f1, f2, order=2):
    sos = signal.butter(order, [f1, min(f2, SR * 0.45)], btype="band", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0)

def osc_saw(freq, n, phase=0.0, max_h=None):
    t = np.arange(n) / SR
    if max_h is None:
        max_h = int(SR * 0.45 / freq)
    max_h = max(1, min(int(max_h), 56))
    out = np.zeros(n)
    for k in range(1, max_h + 1):
        out += np.sin(2 * np.pi * k * freq * t + k * phase) / k
    return out * 0.62

def osc_sq(freq, n, phase=0.0, max_h=None):
    t = np.arange(n) / SR
    if max_h is None:
        max_h = int(SR * 0.45 / freq)
    max_h = max(1, min(int(max_h), 48))
    out = np.zeros(n)
    for k in range(1, max_h + 1, 2):
        out += np.sin(2 * np.pi * k * freq * t + k * phase) / k
    return out * 0.8

class Bus:
    def __init__(self):
        self.x = np.zeros((N, 2))

    def add(self, sig, t, gain=1.0, p=0.0):
        if sig.ndim == 1:
            st = pan(sig, p)
        elif p != 0.0:
            p = max(-0.6, min(0.6, p))
            st = sig * np.array([1.0 - p, 1.0 + p])[None, :]
        else:
            st = sig
        i0 = int(round(t * SR))
        if i0 >= N:
            return
        if i0 < 0:
            st = st[-i0:]
            i0 = 0
        n = min(len(st), N - i0)
        self.x[i0:i0 + n] += st[:n] * gain

# ---------------------------------------------------------------- drums
def make_kick(length=0.42, f_start=170.0, f_end=50.0, pitch_tau=0.030, amp_tau=0.150, click=0.62):
    n = int(length * SR)
    t = np.arange(n) / SR
    f = f_end + (f_start - f_end) * np.exp(-t / pitch_tau)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / amp_tau) * np.clip(t / 0.0012, 0, 1)
    knock = 0.25 * np.sin(2 * np.pi * 195 * t) * np.exp(-t / 0.022)
    nz = hp(rng.standard_normal(n), 2200, 2) * np.exp(-t / 0.0035) * click * 0.5
    sig = body + knock + nz
    sig = np.tanh(sig * 1.5) / 1.2
    sig *= np.clip((length - t) / 0.03, 0, 1)
    return norm(sig, 0.95)

def make_clap(length=0.34, tail_tau=0.105, body_gain=0.32):
    n = int(length * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for i, dt in enumerate([0.0, 0.010, 0.020, 0.032]):
        off = int(dt * SR)
        m = n - off
        seg = rng.standard_normal(m) * np.exp(-np.arange(m) / SR / 0.011)
        out[off:] += seg * (0.85 if i < 3 else 1.0)
    tail = rng.standard_normal(n) * np.exp(-t / tail_tau)
    mix = bp(out * 0.75 + tail * 0.8, 950, 4200, 2)
    body = np.sin(2 * np.pi * 188 * t) * np.exp(-t / 0.045) * body_gain
    sig = mix * 1.7 + body
    sig *= np.clip(t / 0.0012, 0, 1) * np.clip((length - t) / 0.03, 0, 1)
    return norm(sig, 0.9)

def make_snare(length=0.2, tau=0.055):
    n = int(length * SR)
    t = np.arange(n) / SR
    nz = bp(rng.standard_normal(n), 900, 5500, 2) * np.exp(-t / tau)
    body = np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.045) * 0.5
    sig = (nz * 1.5 + body) * np.clip(t / 0.001, 0, 1) * np.clip((length - t) / 0.02, 0, 1)
    return norm(sig, 0.9)

def make_hat(open_=False, tone=0.55, seed_shift=0):
    dur = 0.30 if open_ else 0.075
    n = int(dur * SR)
    t = np.arange(n) / SR
    nz = hp(rng.standard_normal(n), 6800, 3)
    met = np.zeros(n)
    for i, (f, ph) in enumerate([(6300, 0.3), (7900, 1.1), (9200, 2.0), (10500, 0.7), (11800, 2.7)]):
        met += np.sign(np.sin(2 * np.pi * (f + seed_shift * 37) * t + ph))
    met = hp(met / 5.0, 7000, 2)
    mix = nz * 0.85 + met * tone * 0.55
    tau = 0.145 if open_ else 0.026
    sig = mix * np.exp(-t / tau) * np.clip(t / 0.0008, 0, 1) * np.clip((dur - t) / 0.012, 0, 1)
    return norm(sig, 0.85)

def make_shaker():
    dur = 0.07
    n = int(dur * SR)
    t = np.arange(n) / SR
    sig = hp(rng.standard_normal(n), 8200, 2) * np.clip(t / 0.008, 0, 1) * np.exp(-t / 0.018)
    return norm(sig * np.clip((dur - t) / 0.01, 0, 1), 0.7)

# ---------------------------------------------------------------- synths
def make_bass(freq, dur, bright=0.6, vel=1.0):
    rel = 0.035
    n = int((dur + rel) * SR)
    t = np.arange(n) / SR
    saw = osc_saw(freq, n, max_h=min(42, int(9000 / freq)))
    sq = osc_sq(freq, n, max_h=min(24, int(5000 / freq)))
    raw = 0.62 * saw + 0.38 * sq
    dark = lp(raw, 160, 2)
    br = lp(raw, 900 + 1500 * bright, 2)
    fenv = np.exp(-t / (0.040 + 0.045 * bright))
    sig = dark * (1 - 0.72 * fenv) + br * (0.95 * fenv)
    sig += 0.58 * np.sin(2 * np.pi * freq * t)
    sig += 0.26 * np.sin(2 * np.pi * 2 * freq * t) * fenv
    a = np.clip(t / 0.004, 0, 1)
    d = np.exp(-t / (0.24 + dur * 0.55))
    r = np.clip((dur + rel - t) / rel, 0, 1)
    return norm(sig * a * d * r * vel, 0.9)

def make_pluck(freq, dur=0.24, cutoff=3000, tau=0.095, detune=7.0, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    l = osc_saw(freq * 2 ** (detune / 1200), n, max_h=min(26, int(9000 / freq)))
    r = osc_saw(freq * 2 ** (-detune / 1200), n, max_h=min(26, int(9000 / freq)))
    mid = 0.34 * osc_sq(freq, n, max_h=min(16, int(5200 / freq)))
    brL, brR = lp(l + mid, cutoff, 2), lp(r + mid, cutoff, 2)
    dkL, dkR = lp(l + mid, 600, 2), lp(r + mid, 600, 2)
    fenv = np.exp(-t / 0.040)
    a = np.clip(t / 0.002, 0, 1)
    amp = a * np.exp(-t / tau) * np.clip((dur - t) / 0.02, 0, 1) * vel
    L = (dkL * (1 - 0.85 * fenv) + brL * 0.95 * fenv) * amp
    R = (dkR * (1 - 0.85 * fenv) + brR * 0.95 * fenv) * amp
    st = np.stack([L, R], axis=1)
    return norm(st, 0.8)

def make_pad(midis, dur, cutoff=1050, attack=0.22, release=0.35, gain=1.0):
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    L = np.zeros(n)
    R = np.zeros(n)
    for m in midis:
        f = hz(m)
        for det, p in [(-9, -0.9), (0, 0.0), (9, 0.9)]:
            v = osc_saw(f * 2 ** (det / 1200), n, phase=rng.uniform(0, 6.28), max_h=min(22, int(3600 / f)))
            th = (p + 1) * np.pi / 4
            L += v * np.cos(th)
            R += v * np.sin(th)
    raw = np.stack([L, R], axis=1) / (len(midis) * 3)
    raw = lp(raw, cutoff, 2)
    env = (np.clip(t / attack, 0, 1) ** 1.3) * np.clip((dur + release - t) / release, 0, 1)
    return norm(raw * env[:, None], 0.8) * gain

def make_stab(midis, dur=0.65, cutoff=3600, tau=0.24, noise=0.25):
    n = int(dur * SR)
    t = np.arange(n) / SR
    L = np.zeros(n)
    R = np.zeros(n)
    for m in midis:
        f = hz(m)
        for det, p in [(-9, -0.55), (0, 0.0), (9, 0.55)]:
            v = osc_saw(f * 2 ** (det / 1200), n, phase=rng.uniform(0, 6.28), max_h=min(26, int(7000 / f)))
            th = (p + 1) * np.pi / 4
            L += v * np.cos(th)
            R += v * np.sin(th)
    raw = np.stack([L, R], axis=1) / (len(midis) * 3)
    br = lp(raw, cutoff, 2)
    dk = lp(raw, 700, 2)
    fenv = np.exp(-t / 0.10)[:, None]
    sig = dk * (1 - 0.85 * fenv) + br * 0.95 * fenv
    if noise > 0:
        nz = hp(rng.standard_normal((n, 2)), 3000, 2) * np.exp(-t / 0.035)[:, None] * noise
        sig = sig + nz
    env = np.clip(t / 0.003, 0, 1) * np.exp(-t / tau) * np.clip((dur - t) / 0.05, 0, 1)
    return norm(sig * env[:, None], 0.9)

def make_lead(freq, dur=0.26, cutoff=4300, tau=0.20, vel=1.0):
    rel = 0.12
    n = int((dur + rel) * SR)
    t = np.arange(n) / SR
    l = osc_saw(freq * 2 ** (6 / 1200), n, max_h=min(24, int(9000 / freq))) + 0.45 * osc_sq(freq, n, max_h=min(15, int(8000 / freq)))
    r = osc_saw(freq * 2 ** (-6 / 1200), n, max_h=min(24, int(9000 / freq))) + 0.45 * osc_sq(freq, n, max_h=min(15, int(8000 / freq)))
    raw = np.stack([l, r], axis=1) * 0.5
    fenv = np.exp(-t / 0.06)[:, None]
    br = lp(raw, cutoff, 2)
    dk = lp(raw, 1100, 2)
    sig = dk * (1 - fenv) + br * fenv
    env = np.clip(t / 0.004, 0, 1) * np.exp(-t / tau) * np.clip((dur + rel - t) / rel, 0, 1) * vel
    return norm(sig * env[:, None], 0.8)

# ---------------------------------------------------------------- fx
def make_riser(dur, tone=None):
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    nz = rng.standard_normal((n, 2))
    lo = bp(nz, 240, 850, 2)
    mid = bp(nz, 700, 2600, 2)
    hi = bp(nz, 2400, 9500, 2)
    g_lo = np.clip(u / 0.35, 0, 1) * np.clip((1 - u) / 0.05, 0, 1)
    g_mid = np.clip((u - 0.15) / 0.4, 0, 1) * np.clip((1 - u) / 0.05, 0, 1)
    g_hi = np.clip((u - 0.45) / 0.45, 0, 1) * np.clip((1 - u) / 0.04, 0, 1)
    sig = lo * (g_lo * 0.75)[:, None] + mid * (g_mid * 0.9)[:, None] + hi * (g_hi * 1.0)[:, None]
    sig *= (0.08 + 0.92 * u ** 2.1)[:, None]
    if tone is not None:
        f = tone * 2 ** (1.6 * u)
        ph = 2 * np.pi * np.cumsum(f) / SR
        m = (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph))
        trem = 0.75 + 0.25 * np.sin(2 * np.pi * (4 + 14 * u) * t)
        m = m * trem * (u ** 2.3) * np.clip((1 - u) / 0.03, 0, 1)
        sig += pan(m, 0.0) * 0.32
    return norm(sig, 0.9)

def make_crash(dur=1.4, tau=0.38):
    n = int(dur * SR)
    t = np.arange(n) / SR
    nz = rng.standard_normal((n, 2))
    a = hp(nz[:, 0], 3800, 2) * 0.9 + bp(nz[:, 1], 1200, 5000, 2) * 0.7
    sig = np.stack([a, hp(nz[:, 0], 3800, 2) * 0.7 + bp(nz[:, 1], 1200, 5000, 2) * 0.9], axis=1)
    env = np.exp(-t / tau) * np.clip(t / 0.002, 0, 1) * np.clip((dur - t) / 0.08, 0, 1)
    return norm(sig * env[:, None], 0.9)

def make_sub_impact(dur=1.5, f0=78.0, f1=39.0, tau=0.38, thud=0.55):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.11)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sub = np.sin(ph) * np.exp(-t / tau) * np.clip(t / 0.004, 0, 1)
    sub = np.tanh(sub * 1.8) * 0.8
    nz = lp(rng.standard_normal(n), 240, 2) * np.exp(-t / 0.09) * thud * 1.6
    sig = sub + nz
    sig *= np.clip((dur - t) / 0.12, 0, 1)
    return norm(sig, 0.95)

def delay_fx(dry, time=0.375, fb=0.36, wet=0.26, taps=4, pingpong=True):
    out = np.zeros_like(dry)
    for k in range(1, taps + 1):
        d = int(round(time * k * SR))
        if d >= len(dry):
            break
        g = wet * (fb ** (k - 1))
        seg = dry[: len(dry) - d]
        if pingpong and k % 2 == 1:
            out[d:, :] += seg[:, ::-1] * g
        else:
            out[d:, :] += seg * g
    return out

def duck_env(times, depth=0.55, tau=0.085, pre=0.004, hold=0.03):
    g = np.ones(N)
    L = int(0.55 * SR)
    idx = np.arange(L)
    tt = idx / SR
    shape = 1.0 - np.clip(tt / pre, 0, 1)
    # quick drop, exponential recovery after hold
    rec = np.exp(-np.clip(tt - hold, 0, None) / tau)
    curve = 1.0 - depth * (1.0 - rec) * np.clip(tt / 0.006, 0, 1)
    curve = np.where(tt < 0.006, 1.0 - depth * (tt / 0.006), curve)
    for tk in times:
        i0 = int(round(tk * SR))
        if i0 >= N:
            continue
        seg = curve[: min(L, N - i0)]
        g[i0:i0 + len(seg)] = np.minimum(g[i0:i0 + len(seg)], seg)
    return g[:, None]

# ---------------------------------------------------------------- harmony
CH = {
    "Am": {"bass": 45, "arp": [57, 60, 64, 69, 72, 76], "pad": [57, 60, 64, 69], "stab": [57, 60, 64, 69, 72]},
    "F":  {"bass": 41, "arp": [53, 57, 60, 65, 69, 72], "pad": [53, 57, 60, 65], "stab": [53, 57, 60, 65, 69]},
    "C":  {"bass": 36, "arp": [60, 64, 67, 72, 76, 79], "pad": [60, 64, 67, 72], "stab": [60, 64, 67, 72, 76]},
    "G":  {"bass": 43, "arp": [55, 59, 62, 67, 71, 74], "pad": [55, 59, 62, 67], "stab": [55, 59, 62, 67, 71]},
}
BAR_CHORDS = [
    [("Am", 0.0, 2.0)],
    [("F", 0.0, 2.0)],
    [("C", 0.0, 2.0)],
    [("G", 0.0, 2.0)],
    [("Am", 0.0, 2.0)],
    [("F", 0.0, 1.0), ("G", 1.0, 1.0)],
    [("C", 0.0, 2.0)],
    [("G", 0.0, 2.0)],
    [("F", 0.0, 2.0)],
    [("C", 0.0, 2.0)],
]
ARP_PAT = [
    (0, 0, 1.0), (1, 2, 0.55), (2, 1, 0.72), (3, 3, 0.92),
    (4, 2, 0.60), (5, 4, 0.82), (6, 3, 0.76), (7, 1, 0.55),
    (8, 0, 0.96), (9, 2, 0.55), (10, 4, 0.86), (11, 3, 0.72),
    (12, 5, 0.92), (13, 3, 0.66), (14, 2, 0.80), (15, 1, 0.56),
]
BASS_PAT = [
    (0, 0, 1.0, 0.21), (2, 0, 0.80, 0.12), (3, 12, 0.70, 0.11),
    (6, 0, 0.90, 0.19), (8, 0, 1.0, 0.21), (10, 0, 0.80, 0.12),
    (11, 12, 0.80, 0.11), (12, 7, 0.68, 0.12), (14, 12, 0.90, 0.15),
]
ARP_FILTER = [1500, 2000, 2700, 3300, 3500, 2200, 5200, 5000, 3600, 3000]  # bar-level base; bar 5 rises
ARP_OCT = [0, 0, 0, 0, 0, 0, 12, 12, 0, 12]

dec = {}
def get(name, fn):
    if name not in dec:
        dec[name] = fn()
    return dec[name]

kick_s = make_kick()
clap_s = make_clap()
snare_s = make_snare()
hat_c = [make_hat(False, 0.55, s) for s in range(3)]
hat_o = make_hat(True, 0.5)
shaker_s = make_shaker()
crash_s = make_crash()
impact_s = make_sub_impact()

# ---------------------------------------------------------------- buses
drums = Bus()   # kick, clap, snare, hats, shaker
bassb = Bus()
arpb = Bus()
leadb = Bus()
padb = Bus()
stabx = Bus()
fxb = Bus()
sfxb = Bus()    # baked real SFX (optional)

# ---------------------------------------------------------------- drum schedule
kick_times = []
for b in range(9):  # bars 0..8 (0..18 s)
    for beat in range(4):
        t = b * BAR + beat * BEAT
        if abs(t - 11.5) < 1e-6:
            continue  # gap before the drop
        kick_times.append(t)
kick_times.append(19.0)
for t in kick_times:
    g = 0.88 if t not in (19.0,) else 0.76
    drums.add(kick_s, t, g)

clap_times = []
for b in range(9):
    for beat in (1, 3):
        t = b * BAR + beat * BEAT
        if abs(t - 11.5) < 1e-6:
            continue
        clap_times.append(t)
        g = 0.60 if b < 6 else 0.66
        drums.add(clap_s, t, g)
# clap delay-ish extra ghosts on bar 8 montage
# snare roll into 12.0 (bar 5, 11.0 -> 12.0)
for i in range(8):
    t = 11.0 + i * STEP
    vel = 0.30 + 0.70 * (i / 7.0) ** 1.4
    drums.add(snare_s if i % 2 else clap_s, t, 0.46 * vel)
# small rolls into bar 4 (8.0) and into end card (16.0)
for i, t in enumerate([7.625, 7.75, 7.875]):
    drums.add(snare_s, t, 0.24 + 0.07 * i)
for i in range(4):
    t = 15.5 + i * STEP
    drums.add(snare_s, t, 0.30 + 0.10 * i)

# hats: 16ths, open hat on offbeat 8ths in bars 4..9
for b in range(10):
    for s in range(16):
        t = b * BAR + s * STEP
        if b == 9 and t >= 19.25:
            continue
        is_off8 = (s % 4 == 2)
        if is_off8 and 3 <= b <= 8:
            drums.add(hat_o, t, 0.38, 0.3)
            continue
        vel = [0.55, 0.24, 0.72, 0.28][s % 4]
        if b == 9:
            vel *= max(0.0, 1.0 - (t - 18.0) / 1.35)
        if b == 0:
            vel *= 0.9
        drums.add(hat_c[(b + s) % 3], t, 0.30 * vel, 0.24 if s % 2 == 0 else -0.24)
# shaker bars 3..9
for b in range(3, 10):
    for s in range(16):
        t = b * BAR + s * STEP
        if b == 9 and t >= 19.2:
            continue
        p = 0.42 if (s % 2 == 0) else -0.42
        vel = 0.9 if s % 4 == 2 else 0.55
        if b == 9:
            vel *= max(0.0, 1.0 - (t - 18.0) / 1.6)
        drums.add(shaker_s, t, 0.16 * vel, p)

# ---------------------------------------------------------------- bass
for b in range(9):
    if b == 5:
        # F half then G half with rising run into the drop
        for s, off, vel, dur in BASS_PAT:
            if s < 8:
                f = hz(CH["F"]["bass"] + off)
                bassb.add(make_bass(f, dur, bright=0.62 + 0.05 * s, vel=vel), b * BAR + s * STEP, 0.50)
        build = [
            (8, 0, 1.0, 0.21), (10, 0, 0.90, 0.12), (11, 0, 0.90, 0.11),
            (12, 7, 0.90, 0.12), (13, 12, 0.90, 0.11), (14, 12, 0.95, 0.14), (15, 19, 1.0, 0.15),
        ]
        for s, off, vel, dur in build:
            f = hz(CH["G"]["bass"] + off)
            bassb.add(make_bass(f, dur, bright=0.70 + 0.04 * (s - 8), vel=vel), b * BAR + s * STEP, 0.50)
        continue
    chord = BAR_CHORDS[b][0][0]
    bright = 0.50 + 0.03 * b
    for s, off, vel, dur in BASS_PAT:
        f = hz(CH[chord]["bass"] + off)
        bassb.add(make_bass(f, dur, bright=bright, vel=vel), b * BAR + s * STEP, 0.50)
# final long bass note bar 10
bassb.add(make_bass(hz(CH["C"]["bass"]), 1.15, bright=0.42, vel=1.0), 18.0, 0.54)
bassb.add(make_bass(hz(CH["C"]["bass"] + 12), 0.35, bright=0.3, vel=0.7), 19.0, 0.46)

# ---------------------------------------------------------------- arp
for b in range(10):
    for (chord, cstart, cdur) in BAR_CHORDS[b]:
        base_t = b * BAR + cstart
        for s in range(16):
            t = base_t + s * STEP
            if s * STEP >= cdur - 1e-6:
                continue
            if b == 9 and t >= 19.3:
                continue
            idx, deg, vel = ARP_PAT[s]
            tone = CH[chord]["arp"][deg] + ARP_OCT[b]
            # bar 5: filter rises across both halves
            if b == 5:
                cut = 1900 + 3600 * ((s / 15.0) ** 1.5)
            else:
                cut = ARP_FILTER[b]
            if b == 9:
                cut = 3000 + 1400 * (1 - s / 15.0)
                vel *= max(0.0, 1.0 - s / 15.5)
            if b == 0:
                cut = 1300 + 500 * (s / 15.0)
            velocity = vel * (0.92 if b in (0, 1) else 1.0)
            arpb.add(make_pluck(hz(tone), 0.23, cutoff=cut, tau=0.085 + 0.02 * (b >= 6), vel=1.0), t, 0.36 * velocity, (0.32 if s % 2 else -0.32))
        # end chord loop

# ---------------------------------------------------------------- pad
for b in range(1, 10):
    for (chord, cstart, cdur) in BAR_CHORDS[b]:
        t0 = b * BAR + cstart
        if b == 9:
            p = make_pad(CH[chord]["pad"] + [72], 1.85, cutoff=1400, attack=0.06, release=1.0)
            padb.add(p, t0, 0.36)
        else:
            p = make_pad(CH[chord]["pad"], cdur, cutoff=950 + 70 * b, attack=0.16, release=0.22)
            padb.add(p, t0, 0.31)
# opening pad swell under bar 0 (soft)
padb.add(make_pad(CH["Am"]["pad"], 1.9, cutoff=750, attack=0.05, release=0.3), 0.0, 0.24)

# ---------------------------------------------------------------- stabs
stab_sched = [
    (0.0, "Am", 0.55, 0.46), (2.0, "F", 0.50, 0.36), (4.0, "C", 0.50, 0.36),
    (6.0, "G", 0.55, 0.38), (8.0, "Am", 0.50, 0.34), (10.0, "F", 0.50, 0.38),
    (12.0, "C", 0.80, 0.52), (14.0, "G", 0.55, 0.40), (16.0, "F", 0.85, 0.52),
    (18.0, "C", 0.90, 0.50),
]
for t, chord, dur, g in stab_sched:
    cutoff = 4200 if t in (12.0, 16.0, 18.0) else 3200
    stabx.add(make_stab(CH[chord]["stab"], dur=dur, cutoff=cutoff, tau=0.26 if t in (12.0, 16.0, 18.0) else 0.20), t, g * 1.08)
# extra off-beat stabs for montage bar 8 (14-16): every 8th on beats 2, 2.5, 3.5? subtle
for t, chord in [(14.75, "G"), (15.5, "G")]:
    stabx.add(make_stab(CH[chord]["stab"], dur=0.35, cutoff=3000, tau=0.12, noise=0.35), t, 0.26)

# ---------------------------------------------------------------- lead hook
lead_notes = [
    # bar 6 (12-14, C)
    (12.0, 76, 0.30, 0.92), (12.25, 79, 0.20, 0.78), (12.50, 81, 0.20, 0.88), (12.75, 79, 0.20, 0.78),
    (13.0, 76, 0.30, 0.90), (13.25, 74, 0.20, 0.78), (13.50, 76, 0.20, 0.85), (13.75, 79, 0.22, 0.88),
    # bar 7 (14-16, G)
    (14.0, 79, 0.30, 0.92), (14.25, 81, 0.20, 0.78), (14.50, 83, 0.20, 0.90), (14.75, 81, 0.20, 0.78),
    (15.0, 79, 0.30, 0.90), (15.25, 74, 0.20, 0.78), (15.50, 79, 0.20, 0.86), (15.75, 83, 0.20, 0.90),
    # resolve (18.0, C)
    (18.0, 76, 0.28, 0.85), (18.25, 79, 0.28, 0.80), (18.50, 84, 1.0, 0.82),
]
for t, m, dur, vel in lead_notes:
    leadb.add(make_lead(hz(m), dur=dur, cutoff=4400, tau=0.20, vel=vel), t, 0.36, 0.18 if int(round(t * 8)) % 2 else -0.18)

# ---------------------------------------------------------------- fx
fxb.add(impact_s, 0.0, 0.62)
fxb.add(crash_s, 0.0, 0.42)
for t, g in [(2.0, 0.30), (6.0, 0.32), (10.0, 0.34), (11.0, 0.70), (12.0, 0.78), (16.0, 0.74), (18.0, 0.62)]:
    fxb.add(impact_s, t, g)
for t, g in [(12.0, 0.62), (16.0, 0.58), (18.0, 0.46), (14.0, 0.34)]:
    fxb.add(make_crash(1.2, 0.30), t, g)

risers = [
    (1.35, 0.65, 0.24, None),
    (5.30, 0.70, 0.30, hz(57)),
    (9.42, 0.58, 0.30, None),
    (10.25, 1.75, 0.42, hz(55)),
    (13.35, 0.65, 0.26, None),
    (14.65, 1.35, 0.42, hz(67)),
]
for t, d, g, tone in risers:
    fxb.add(make_riser(d, tone), t, g)

# reverse-swell noise just before 2.0 / 6.0 / 10.0 for air
def make_rev(dur=0.35):
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    nz = hp(rng.standard_normal((n, 2)), 2500, 2) * (u ** 3)[:, None] * np.clip((1 - u) / 0.03, 0, 1)[:, None]
    return norm(nz, 0.7)
for t, g in [(1.65, 0.20), (5.65, 0.20), (9.62, 0.20)]:
    fxb.add(make_rev(0.35), t, g)

# ---------------------------------------------------------------- real SFX layer (Pixabay-licensed, bundled with HyperFrames)
SFX_DIR = os.path.join(os.path.dirname(__file__), "sfx_src")
_sfx_cache = {}

def load_sfx(name, peak=0.9):
    if name not in _sfx_cache:
        x, sr = sf.read(os.path.join(SFX_DIR, name + ".wav"))
        if x.ndim > 1:
            x = x.mean(axis=1)
        if sr != SR:
            raise RuntimeError("unexpected sr")
        _sfx_cache[name] = x / (np.max(np.abs(x)) + 1e-9) * peak
    return _sfx_cache[name]

def add_sfx(name, t_peak, gain=0.3, max_dur=None, fade_out=0.03):
    x = load_sfx(name).copy()
    if max_dur is not None:
        n = int(max_dur * SR)
        if n < len(x):
            x = x[:n].copy()
            f = min(int(fade_out * SR), len(x))
            x[-f:] *= np.linspace(1, 0, f)
    w = int(0.008 * SR)
    env = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, mode="same"))
    pk = int(np.argmax(env))
    sfxb.add(x, t_peak - pk / SR, gain)

# hook / transitions in
add_sfx("pop", 0.50, 0.34, max_dur=0.42)
add_sfx("pop", 1.00, 0.30, max_dur=0.42)
add_sfx("whoosh-short", 1.86, 0.30)
add_sfx("whoosh-short", 5.64, 0.34)
add_sfx("whoosh-short", 6.06, 0.24)
add_sfx("pop", 3.74, 0.24, max_dur=0.40)
add_sfx("pop", 3.93, 0.26, max_dur=0.40)
# code world
add_sfx("typing", 6.75, 0.22, max_dur=1.18, fade_out=0.08)
add_sfx("click", 7.50, 0.55)
add_sfx("click-soft", 7.58, 0.30, max_dur=0.28)
add_sfx("click-soft", 7.74, 0.28, max_dur=0.28)
add_sfx("click-soft", 7.90, 0.30, max_dur=0.28)
add_sfx("pop", 8.00, 0.32, max_dur=0.46)
add_sfx("whoosh-short", 9.56, 0.34)
# fusion
add_sfx("whoosh-short", 10.10, 0.28)
add_sfx("pop", 10.52, 0.36, max_dur=0.5)
add_sfx("impact-bass-1", 11.0, 0.30, max_dur=0.95)
add_sfx("pop", 11.30, 0.27, max_dur=0.30)
add_sfx("pop", 11.54, 0.27, max_dur=0.30)
add_sfx("pop", 11.70, 0.29, max_dur=0.30)
add_sfx("impact-bass-1", 12.0, 0.34, max_dur=1.3)
add_sfx("whoosh-short", 12.46, 0.18)
# montage
add_sfx("whoosh", 14.03, 0.34)
add_sfx("click-soft", 14.31, 0.34, max_dur=0.28)
add_sfx("whoosh-short", 14.54, 0.26)
add_sfx("pop", 14.80, 0.28, max_dur=0.34)
add_sfx("pop", 15.06, 0.30, max_dur=0.38)
add_sfx("whoosh-short", 15.31, 0.26)
add_sfx("pop", 15.56, 0.28, max_dur=0.38)
add_sfx("whoosh-short", 15.81, 0.34)
# end card
add_sfx("impact-bass-1", 16.0, 0.34, max_dur=1.3)
add_sfx("whoosh-short", 16.64, 0.32)

# ---------------------------------------------------------------- mix
# sidechain on bass, pad, arp, lead
duck_bass = duck_env(kick_times, depth=0.46, tau=0.085, hold=0.035)
duck_pad = duck_env(kick_times, depth=0.60, tau=0.10, hold=0.04)
duck_arp = duck_env(kick_times, depth=0.22, tau=0.075, hold=0.03)
duck_lead = duck_env(kick_times, depth=0.18, tau=0.075, hold=0.03)

arp_delay = delay_fx(arpb.x * duck_arp, time=0.375, fb=0.36, wet=0.24, taps=4) * duck_arp
lead_delay = delay_fx(leadb.x * duck_lead, time=0.375, fb=0.42, wet=0.30, taps=5) * duck_lead

mix = (
    drums.x * 0.98
    + bassb.x * duck_bass * 0.96
    + (arpb.x * duck_arp + arp_delay) * 0.92
    + (leadb.x * duck_lead + lead_delay) * 0.92
    + padb.x * duck_pad * 0.95
    + stabx.x * 0.95
    + fxb.x * 0.95
    + sfxb.x
)

# master polish: clean sub, brighten presence, gentle glue saturation, trim
mix = hp(mix, 34, 3)
mix = mix + 0.24 * hp(mix, 1400, 2) + 0.14 * hp(mix, 4500, 2)
peak = np.max(np.abs(mix))
mix = np.tanh(mix / max(peak, 1e-9) * 1.35) / np.tanh(1.35)
# final fade edges
fade_in = int(0.004 * SR)
fade_out = int(0.12 * SR)
mix[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
mix[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
peak = np.max(np.abs(mix))
mix = mix / peak * 0.89  # about -1 dBFS before loudness master

raw_path = os.path.join(OUT_DIR, "h3n-score-raw.wav")
sf.write(raw_path, mix.astype(np.float32), SR, subtype="FLOAT")
print("wrote", os.path.abspath(raw_path), "peak", 20 * np.log10(np.max(np.abs(mix))), "dur", len(mix) / SR)

# ---------------------------------------------------------------- delivery master: loudness gain + look-ahead peak limiter
from scipy.ndimage import minimum_filter1d

MASTER_GAIN_DB = float(os.environ.get("MASTER_GAIN_DB", "1.20"))
CEILING = 0.82          # -1.72 dBFS sample ceiling -> true peak stays under -1.0 dBTP
LOOKAHEAD_MS = 2.0
RELEASE_MS = 90.0

def master_limit(x, gain_db, ceiling=CEILING, lookahead_ms=LOOKAHEAD_MS, release_ms=RELEASE_MS):
    y = x * (10.0 ** (gain_db / 20.0))
    la = max(1, int(SR * lookahead_ms / 1000.0))
    pk = np.max(np.abs(y), axis=1)
    g_need = np.minimum(1.0, ceiling / np.maximum(pk, 1e-9))
    # look-ahead: minimum required gain over [i, i + 2*la] so the gain ramps down before a peak arrives
    g_fwd = minimum_filter1d(g_need, size=2 * la + 1, origin=-la, mode="nearest")
    rel = float(np.exp(-1.0 / (SR * release_ms / 1000.0)))
    g = np.empty_like(g_fwd)
    cur = 1.0
    for i in range(len(g_fwd)):
        t = g_fwd[i]
        cur = t if t < cur else t + (cur - t) * rel
        g[i] = cur
    return y * g[:, None], g

mix_m, gr = master_limit(mix, MASTER_GAIN_DB)
mix_path = os.path.join(OUT_DIR, "h3n-showreel-mix.wav")
sf.write(mix_path, mix_m.astype(np.float32), SR, subtype="PCM_24")
gr_db = 20 * np.log10(np.maximum(gr, 1e-9))
print("wrote", os.path.abspath(mix_path), "gain", MASTER_GAIN_DB, "dB  peak", round(20 * np.log10(np.max(np.abs(mix_m))), 2),
      "dBFS  max GR", round(float(gr_db.min()), 2), "dB  time in limiting(>0.1dB)", round(float(np.mean(gr_db < -0.1)) * 100, 2), "%  dur", len(mix_m) / SR)

# section RMS report
for name, t0, t1 in [("hook", 0, 2), ("chem", 2, 6), ("code", 6, 10), ("collide", 10, 12), ("drop", 12, 14), ("montage", 14, 16), ("endcard", 16, 18), ("resolve", 18, 20)]:
    seg = mix[int(t0 * SR):int(t1 * SR)]
    print(f"  {name:8s} rms={20*np.log10(np.sqrt(np.mean(seg**2))+1e-9):6.1f} dB  peak={20*np.log10(np.max(np.abs(seg))+1e-9):6.1f} dB")
