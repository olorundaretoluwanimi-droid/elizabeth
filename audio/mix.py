#!/usr/bin/env python3
"""Score, foley and narration for Works Town Ep. 1, "What Happened to Elizabeth? The £10 Town Holden Built" → out/mix.wav (48 kHz stereo).
Timing from ../film.json and cues.json.

THE SCORE (original, written in code; D major, 70 BPM; one score at a time):
  cold open — piano, the clarinet states the tune ("the passage": D–F♯–A–D | C♯–B–A, a rise like a ship setting out); stops dead at the title
  before    — harp and open fifths in the low strings, sparse, no tune (Kaurna Country: no pastiche, just space)
  1955      — piano and violas; the tune on piano
  1958 £10  — the fullest: piano, harp, strings, the clarinet tune
  factory   — a piano pulse in quavers (the line), cellos; the tune on a soft horn
  children  — harp and flute, light
  1985      — B minor: cellos and piano; the tune on clarinet, in minor
  2005      — D major again, piano pulse and violas; the tune on flute
  2013      — low strings held under the evidence, no tune (no side taken)
  2017      — solo piano, very sparse
  now       — respect: horn and strings restate the tune quietly; piano alone under the credits
Sound marks (all synthesised, no recordings): a distant ship's horn opens the film and answers a factory siren on the last day;
a brass tag clink as each chapter's year tag lands; series foley (soft shutter on photo cut-ins, paper for cards, a low stamp thump), quiet room tone.
Balance: narration lines levelled alike; score evened (−4/+3 dB) and ducked under the voice; nothing jumps out."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
from scipy.signal import fftconvolve
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, bp, hp, lp, noise, env_exp, t_, thump, norm, limit, brown
F = json.load(open(os.path.join(D, 'film.json'), encoding='utf-8')); DUR = F['dur']; SC = F['scenes']; VO = {v['id']: v for v in F['voice']}
CU = json.load(open(os.path.join(D, 'audio/cues.json')))
N = int(DUR * SR); S.seed(55); np.random.seed(55)
BPM = 70; BEAT = 60 / BPM; BAR = 4 * BEAT
ev = []
def E(t, inst, p, d, v=.6, pan=0, g=.3, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
def oc(n, k): return n[:-1] + str(int(n[-1]) + k)
CH = {'D': ('D2', ['A3', 'D4', 'F#4']), 'Bm': ('B1', ['B3', 'D4', 'F#4']), 'G': ('G1', ['B3', 'D4', 'G4']), 'A': ('A1', ['A3', 'C#4', 'E4']),
      'Em': ('E2', ['B3', 'E4', 'G4']), 'F#m': ('F#1', ['A3', 'C#4', 'F#4'])}
TUNE = [(0, 'D4', 1), (1, 'F#4', 1), (2, 'A4', 1), (3, 'D5', 3), (6, 'C#5', 1), (7, 'B4', 1), (8, 'A4', 4)]
TUNE_MIN = [(0, 'B3', 1), (1, 'D4', 1), (2, 'F#4', 1), (3, 'B4', 3), (6, 'A4', 1), (7, 'G4', 1), (8, 'F#4', 4)]
TUNE_CH = ['D', 'G', 'A']; TUNE_CH_MIN = ['Bm', 'G', 'F#m']
OV = {}; GRID = [0.0]; REC = [False]
def C_(t, ch): k = int(round(t * 10)); return OV.get(k, OV.get(k - 1, OV.get(k + 1, ch)))
def EE(*a, **k):
    if REC[0]: E(*a, **k)
def tune(t0, inst, v=.45, g=.2, pan=0, tr=0, minor=False):
    g0 = GRID[0]; kb = max(0, int(np.ceil((t0 - g0 - .05) / BAR))); t0 = g0 + kb * BAR
    for j, ch in enumerate(TUNE_CH_MIN if minor else TUNE_CH): OV[int(round((t0 + j * BAR) * 10))] = ch
    for b, p, n in (TUNE_MIN if minor else TUNE): EE(t0 + b * BEAT, inst, oc(p, tr) if tr else p, n * BEAT * .95, v, pan, g)
def low(bb): return oc(bb, 1) if bb[-1] == '1' else bb
def bars_in(a, b):
    t, i = a, 0
    while t < b - .5: yield t, i; t += BAR; i += 1
title = next(s for s in SC if s['type'] == 'title'); endcard = next(s for s in SC if s['type'] == 'end')
tags = [s for s in SC if s['type'] == 'tag']; NAMES = ['plains', 'c55', 'c58', 'fac', 'kids', 'c85', 'c05', 'c13', 'c17', 'now']
spans = [('hook', 0.0, title['t0'])] + [(NAMES[i], s['t0'], tags[i + 1]['t0'] if i + 1 < len(tags) else DUR) for i, s in enumerate(tags)]
PROG = ['D', 'Bm', 'G', 'A']; PROG_M = ['Bm', 'G', 'D', 'F#m']

for PASS in (0, 1):
  REC[0] = bool(PASS); ev.clear()
  for idx, (name, a, b) in enumerate(spans):
    m0 = a + 2.9 if name != 'hook' else VO['h01']['t'] + .2   # after the tag has landed
    GRID[0] = m0
    if name != 'hook': EE(a + .45, 'piano', 'D2', 3.0, .3, 0, .12)   # a low D under each tag landing
    if name == 'hook':
        for t, i in bars_in(m0, title['t0'] - .8):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            EE(t, 'piano', low(bb)[:-1] + '2', BAR * 1.05, .3, -.1, .14)
            for k, p in enumerate(cc): EE(t + BEAT * (1 + k), 'piano', p, BEAT * 1.6, .24, .1, .09)
        tune(VO['h02']['t'], 'clarinet', v=.42, g=.15, pan=.1)
    elif name == 'plains':
        for t, i in bars_in(m0, b - .5):
            EE(t, 'contrabass', 'D2', BAR + .3, .28, 0, .09, attack=1.2); EE(t, 'cellos', 'A2', BAR + .3, .24, -.2, .08, attack=1.2)
            for k, p in enumerate(['D3', 'A3', 'E4', 'F#4'] if i % 2 == 0 else ['D3', 'A3', 'D4', 'E4']): EE(t + k * BEAT * .75, 'harp', p, BEAT * 3, .3, .2, .1)
    elif name in ('c55', 'c58'):
        full = name == 'c58'
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            EE(t, 'piano', low(bb)[:-1] + '2', BAR, .28, -.1, .12)
            for k in (1, 2, 3): EE(t + k * BEAT, 'piano', cc[k - 1], BEAT * 1.4, .22, .15, .08)
            EE(t, 'violas', cc[0], BAR + .3, .24, -.15, .06, attack=.9)
            if full: EE(t, 'cellos', low(bb), BAR + .3, .26, -.2, .07, attack=.9)
            if full and i % 2 == 1: [EE(t + k * BEAT * .5, 'harp', p, BEAT * 2, .26, .25, .07) for k, p in enumerate(cc + [oc(cc[0], 1)])]
        tune(m0 + BAR * 2, 'clarinet' if full else 'piano', v=.42, g=.15 if full else .13, pan=-.1)
        if full: tune(m0 + BAR * 12, 'clarinet', v=.4, g=.14, pan=.1)
    elif name in ('fac', 'c05'):
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            for k in range(8): EE(t + k * BEAT / 2, 'piano', cc[(k % 2) + (1 if k % 4 == 3 else 0)], BEAT * .45, .2 if k % 2 else .24, .1, .065)
            EE(t, 'cellos' if name == 'fac' else 'violas', low(bb) if name == 'fac' else cc[0], BAR + .3, .26, -.2, .07, attack=.8)
            EE(t, 'contrabass', low(bb), BAR, .26, 0, .07, attack=.4)
        tune(m0 + BAR * 2, 'horn' if name == 'fac' else 'flute', v=.4, g=.13, pan=.1, tr=-1 if name == 'fac' else 0)
    elif name == 'kids':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            for k, p in enumerate([low(bb)[:-1] + '3'] + cc): EE(t + k * BEAT * .5, 'harp', p, BEAT * 2.5, .28, .2, .09)
            EE(t, 'violas', cc[1], BAR + .3, .2, -.2, .05, attack=1.0)
        tune(m0 + BAR * 2, 'flute', v=.4, g=.13, pan=-.1)
    elif name == 'c85':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .3, -.2, .1, attack=.8); EE(t, 'piano', low(bb)[:-1] + '2', BAR, .26, 0, .1)
            EE(t + 2 * BEAT, 'piano', cc[1], BEAT * 1.5, .2, .2, .07)
        tune(m0 + BAR * 2, 'clarinet', v=.38, g=.13, minor=True)
    elif name == 'c13':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, ['Bm', 'G', 'Em', 'F#m'][i % 4]); bb, cc = CH[ch]
            EE(t, 'contrabass', low(bb), BAR + .3, .28, 0, .09, attack=1.0); EE(t, 'cellos', cc[0][:-1] + '3', BAR + .3, .26, -.2, .08, attack=1.0)
    elif name == 'c17':
        for t, i in bars_in(m0, b - .5):
            ch = C_(t, PROG_M[i % 4]); bb, cc = CH[ch]
            EE(t, 'piano', low(bb)[:-1] + '2', BAR * 1.3, .24, 0, .09)
            if i % 2 == 0: EE(t + 2 * BEAT, 'piano', cc[2], BEAT * 2.5, .2, .15, .07)
    elif name == 'now':
        for t, i in bars_in(m0, endcard['t0'] - .5):
            ch = C_(t, PROG[i % 4]); bb, cc = CH[ch]
            EE(t, 'cellos', low(bb), BAR + .3, .28, -.2, .09, attack=.9); EE(t, 'violas', cc[0], BAR + .3, .22, .15, .06, attack=1.0)
            EE(t, 'piano', cc[2], BEAT * 2, .2, .2, .07)
        tune(m0 + BAR * 3, 'horn', v=.42, g=.15, tr=-1)
        te = endcard['t0'] + 2.0; GRID[0] = te; tune(te, 'piano', v=.36, g=.15)
        for p in ('D2', 'A3', 'D4', 'F#4'): EE(te + 12 * BEAT, 'piano', p, 7, .3, .1, .12)

bounds = [(a, b) for _, a, b in spans]
def inside(t):
    for a, b in bounds:
        if a <= t < b: return b
    return DUR
ev = [e for e in ev if e['t'] < DUR - 1]
for e in ev: bnd = inside(e['t']); e['dur'] = max(.1, min(e['dur'], bnd - e['t'] - .15))
mus = S.render(ev, dur=DUR, master=False)[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
mus = S.room(mus, size=.65, mix=.24)
_e = np.sqrt(uniform_filter1d((mus ** 2).mean(1), int(2.0 * SR)) + 1e-12); _on = _e > np.percentile(_e, 20) * 1.5
_g = np.where(_on, np.clip(np.median(_e[_on]) / _e, 10 ** (-4 / 20), 10 ** (3 / 20)), 1.0); mus *= uniform_filter1d(_g, int(1.5 * SR))[:, None]
i0 = int((title['t0'] - .02) * SR); mus[i0:int((title['t0'] + 8.0) * SR)] = 0           # the cold open's music stops dead at the title
for s in tags:                                                                           # each chapter: the music breathes out into the tag
    i0, i1 = int((s['t0'] - 1.2) * SR), int((s['t0'] - .05) * SR)
    mus[i0:i1] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, i1 - i0)))[:, None]

# ── sound marks and foley ──
fx = np.zeros((N, 2), np.float32)
def distance(y, wet=.5):
    ir = np.zeros(int(SR * 2.4)); ir[0] = 1
    for d, g in [(.03, .45), (.061, .32), (.1, .25), (.55, .14), (1.1, .08)]: ir[int(d * SR)] += g
    r = np.random.default_rng(3); ir[int(.2 * SR):] += .04 * r.standard_normal(len(ir) - int(.2 * SR)) * np.exp(-np.arange(len(ir) - int(.2 * SR)) / SR / .6)
    return lp(fftconvolve(y, ir)[:len(y) + int(SR * 2.4)], 1800)
def ship_horn(d=3.2):   # a liner's horn far off across the water: two low tones, a beat between them
    t = np.arange(int(d * SR)) / SR; e = np.clip(t / .25, 0, 1) * np.clip((d - .6 - t) / .5, 0, 1)
    y = sum(a * np.sign(np.sin(2 * np.pi * f * t)) * .3 + a * np.sin(2 * np.pi * f * t) for f, a in [(98, 1), (123.5, .7)])
    z = distance(lp(y, 700) * e); return (z / np.abs(z).max() * .3).astype(np.float32)
def siren(d=6.0):   # the works siren winding up and down, far off
    t = np.arange(int(d * SR)) / SR; up = 1 - np.exp(-t / .7); dn = np.where(t < 3.0, 1, np.cos(np.clip((t - 3.0) / 2.6, 0, 1) * np.pi / 2) ** 2)
    f0 = 110 + 260 * up * dn; ph = 2 * np.pi * np.cumsum(f0) / SR; y = sum((1 / k) * np.sin(k * ph) for k in range(1, 7)) * up * dn
    z = distance(lp(y, 1300)); return (z / np.abs(z).max() * .25).astype(np.float32)
def clink(v=1.0):   # the brass tag catching on its nail
    n = int(1.2 * SR); tt = np.arange(n) / SR; r = np.random.default_rng(7); s = np.zeros(n)
    for f, a, dc in [(1870, 1.0, .5), (3240, .7, .34), (4960, .5, .24), (6710, .3, .16), (2410, .35, .4)]: s += a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt / dc)
    s += 1.4 * hp(r.standard_normal(n), 3000) * np.exp(-tt / .004); return (s / np.abs(s).max() * v).astype(np.float32)
def shutter(v=1.0):
    d = .09; a_ = hp(noise(d), 2000) * env_exp(d, .006); b_ = np.pad(hp(noise(.05), 1500) * env_exp(.05, .005), (int(.045 * SR), 0))[:len(a_)]; return norm(a_ + b_ * .8) * v
def paper(v=1.0): d = .25; return bp(noise(d), 1200, 6000) * env_exp(d, .05) * (1 - np.exp(-t_(d) / .01)) * v
h = ship_horn(); add(fx, h, .25, .55, -.1); add(fx, h, .27, .55, .1)                  # the cold open: a ship far off
e4 = next(s for s in SC if s.get('line') == 'e04'); y = siren(); add(fx, y, e4['t0'] + .1, .5, -.05); add(fx, y, e4['t0'] + .12, .5, .05)   # answered on the last day
for c in CU['cues']:
    if c['k'] == 'tag': y = clink(); add(fx, y, c['t'], .16, .05)
    elif c['k'] == 'shutter': add(fx, shutter(.5), c['t'], .1, -.2)
    elif c['k'] == 'paper': add(fx, paper(.7), c['t'] + .15, .16, .2)
    elif c['k'] == 'stamp': add(fx, thump(.25, 140), c['t'], .05, .2)
    elif c['k'] == 'horn' and c['t'] > 5: h = ship_horn(2.6); add(fx, h, c['t'], .35, 0)
I_, isr = sf.read(os.path.join(D, '../workstown-title/audio/ident.wav')); I_ = soxr.resample(I_, isr, SR) if isr != SR else I_
I_ = I_.astype(np.float32) if I_.ndim == 2 else np.repeat(I_[:, None], 2, 1).astype(np.float32)
add(fx, I_[:, 0], title['t0'], .42, -.1); add(fx, I_[:, 1], title['t0'], .42, .1)
fx += np.repeat(lp(brown(DUR), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
# ── narration ──
voc = np.zeros((N, 2), np.float32); spans_v = []
for k, v in VO.items():
    y, sr = sf.read(os.path.join(D, f'audio/vo/{k}.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = soxr.resample(y, sr, SR); fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); vo = e > np.percentile(e, 60) * .35
    y = y / (np.sqrt((fr[vo] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); spans_v.append((v['t'], v['t'] + len(y) / SR))
g = np.ones(N)
for a, b in spans_v: g[int(a * SR):int(b * SR)] = np.minimum(g[int(a * SR):int(b * SR)], .36)
g = uniform_filter1d(g, int(.5 * SR)); mus *= g[:, None]
h7 = VO['h07']; i0, i1 = int(h7['t'] * SR), int((h7['t'] + h7['d'] + .2) * SR); fx[i0:i1] *= .55   # the ident under "This is Works Town."
out = mus * 14.0 + fx * .7 + voc
tail = int(3.0 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
def tp_limit(x, ceil):
    from scipy.signal import resample_poly
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    up = resample_poly(x, 4, 1); n = int(.004 * SR * 4)
    gg = np.minimum(1, ceil / np.maximum(maximum_filter1d(np.abs(up), 2 * n + 1), 1e-9)); gg = uniform_filter1d(minimum_filter1d(gg, 2 * n + 1), n)
    return resample_poly(up * gg, 1, 4)[:len(x)]
out = np.stack([tp_limit(limit(out[:, c], .5), .45) for c in range(2)], 1)
os.makedirs(os.path.join(D, 'out'), exist_ok=True); sf.write(os.path.join(D, 'out/mix.wav'), out.astype(np.float32), SR)
def db(a): return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-12)
vm = np.zeros(N, bool)
for a, b in spans_v: vm[int(a * SR):int(b * SR)] = True
print('parts under voice: music', round(db((mus * 14)[vm]), 1), 'fx', round(db((fx * .7)[vm]), 1)); print('mix', round(DUR, 1), 's | voice', round(db(voc[vm]), 1), 'bed under voice', round(db((mus * 14 + fx * .7)[vm]), 1), 'music alone', round(db((mus * 14)[~vm]), 1))
