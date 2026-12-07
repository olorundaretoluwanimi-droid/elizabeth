#!/usr/bin/env python3
"""Works Town channel trailer (~65 s): trailer/lines.json + cleaned VO → trailer/film.json and trailer/mix.wav. Run with the library Python.
Pictures and graphics come from Episode 1 (../index.html, ../assets). Score: a low slow figure under the board, a clink as each tag lands,
the Episode 1 tune on horn under "This is Works Town". Original, synthesised/sampled in code; no third-party audio."""
import json, os, sys, glob
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)); E = os.path.dirname(D)
LIB = os.path.expanduser('~/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio import sampler as S
from core.audio.sfx import SR, add, hp, lp, brown, limit
L = json.load(open(f'{D}/lines.json', encoding='utf-8')); DUR = {k: sf.info(f'{D}/vo/{k}.wav').duration for k in [l['id'] for l in L]}
NAA = lambda c: f'NAA: {c} (PUBLIC DOMAIN)'
SH = {
 't1': dict(type='tally', drift=1),
 't2': dict(type='tally', lift=.3),
 't3': dict(type='wall', tag='PHOTOS: FIVE YEARS (CC BY-SA 3.0) · KAARENMAX19 (CC BY-SA 4.0) · NAA: A1200, L50069 (PUBLIC DOMAIN)', photos=[
    dict(img='c_witt', x=400, y=470, w=560, h=440, r=-2, at=-.38, cap="WITTENOOM'S NAME TAKEN OFF · WA, 2010", grade='m'), dict(img='c_whyalla', x=980, y=500, w=560, h=440, r=1.5, at=-.6, cap='WHYALLA STEELWORKS · 2011', grade='m'),
    dict(img='n11793180', x=1540, y=470, w=480, h=470, r=-1, at=-.8, cap='GMH ELIZABETH · 1964')], cam=[[0, 960, 540, 1, 0], [8, 960, 540, 1.04, 0]]),
 't4': dict(type='wall', tag='NATIONAL ARCHIVES OF AUSTRALIA (PUBLIC DOMAIN)', photos=[
    dict(img='n8275500', x=420, y=480, w=540, h=430, r=-2, at=.05, cap='ELIZABETH · 1958'), dict(img='n11739423', x=990, y=500, w=540, h=430, r=1.5, at=-.42, cap='SOUTH PRIMARY · 1957'),
    dict(img='n11435432', x=1540, y=480, w=460, h=450, r=-1, at=-.7, cap='THE ROSE AND CROWN · 1965')], cam=[[0, 960, 540, 1, 0], [6, 960, 540, 1.04, 0]]),
 't5': dict(type='hero', img='c_plant12', tag='PHOTO: ORDERINCHAOS (CC BY-SA 3.0)', cap='Holden Elizabeth plant · 2012', box=[0, 0, 1920, 1080], darken=1, capTop=1, z=[1.0, 1.08], noflash=1),
}
scenes, subs, voice, clinks = [], [], [], []; t = .8; board = None
for l in L:
    i, d = l['id'], DUR[l['id']]; vt = t
    if i in SH: sc = dict(SH[i]); sc.update(t0=round(0 if i == 't1' else vt - .3, 3), line=i, vd=d); scenes.append(sc)
    if i == 't6': board = dict(type='tally', t0=round(vt - .4, 3), line=i, vd=d); scenes.append(board); r = vt - board['t0']; board['towns'] = [round(r + f * d, 2) for f in (.0, .1, .19, .3, .4)]
    if i == 't7': board['stamps'] = round(vt - board['t0'], 2)
    if i == 't8': board['wt'] = round(vt - board['t0'] - .5, 2)
    if i == 't9': board['sub'] = round(vt - board['t0'] + .1, 2)
    voice.append(dict(id=i, t=round(vt, 3), d=d)); tot = sum(len(s) for s in l['subs']); a = vt
    for s in l['subs']: b = a + d * len(s) / tot; subs.append(dict(t0=round(a, 3), t1=round(b, 3), text=s)); a = b
    t = vt + d + (.9 if i in ('t2', 't5', 't7') else .55)
DURT = round(t + 2.6, 3)
for a, b in zip(scenes, scenes[1:] + [None]): a['t1'] = b['t0'] if b else DURT
for x_ in board['towns']: clinks.append(board['t0'] + x_ + .18)
clinks += [board['t0'] + board['wt'] + .18, board['t0'] + board['sub'] + .18]
for s in scenes:
    for p in s.get('photos', []): a = p['at']; clinks.append(s['t0'] + (a if a >= 0 else -a * s['vd']) + .05)
json.dump(dict(dur=DURT, scenes=scenes, subs=subs, voice=voice, credits=[]), open(f'{D}/film.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('trailer', DURT, 's')
# ── sound ──
N = int(DURT * SR); BEAT = 60 / 66; ev = []
def E_(t, inst, p, d, v, pan, g, **k): ev.append(dict(t=t, inst=inst, pitch=p, dur=d, vel=v, pan=pan, gain=g, **k))
wt = board['t0'] + board['wt']
for k in range(int((wt - 1) / (2 * BEAT))):   # the low slow figure: D2 · A2 under the board, then the pictures
    t0 = .3 + k * 2 * BEAT; E_(t0, 'contrabass', ['D2', 'D2', 'B1', 'A1'][k // 2 % 4], 2 * BEAT + .3, .3, 0, .1, attack=.6)
    if k % 2 == 0: E_(t0, 'piano', ['D3', 'A2', 'B2', 'A2'][k // 2 % 4], BEAT * 3, .24, .1, .1)
for b, p, n in [(0, 'D4', 1), (1, 'F#4', 1), (2, 'A4', 1), (3, 'D5', 3), (6, 'C#5', 1), (7, 'B4', 1), (8, 'A4', 4)]:
    E_(wt + .2 + b * BEAT, 'horn', p[:-1] + str(int(p[-1]) - 1), n * BEAT * .95, .42, 0, .15)
for p in ('D2', 'A3', 'D4', 'F#4'): E_(wt + .2, 'cellos' if p == 'D2' else 'violas', p, 12 * BEAT, .26, 0, .07, attack=1.0)
mus = S.render(ev, dur=DURT, master=False)[:N]; mus = np.pad(mus, ((0, max(0, N - len(mus))), (0, 0)))[:N]; mus = S.room(mus, size=.6, mix=.24)
fx = np.zeros((N, 2), np.float32)
def clink(v=1.0):
    n = int(1.1 * SR); tt = np.arange(n) / SR; r = np.random.default_rng(7); y = np.zeros(n)
    for f, a, dc in [(1870, 1.0, .5), (3240, .7, .34), (4960, .5, .24), (6710, .3, .16), (2410, .35, .4)]: y += a * np.sin(2 * np.pi * f * tt + r.uniform(0, 6)) * np.exp(-tt / dc)
    y += 1.4 * hp(r.standard_normal(n), 3000) * np.exp(-tt / .004); return (y / np.abs(y).max() * v).astype(np.float32)
for c in clinks: add(fx, clink(), c, .12, 0)
fx += np.repeat(lp(brown(DURT), 400)[:N, None] * .007, 2, axis=1).astype(np.float32)
voc = np.zeros((N, 2), np.float32); g = np.ones(N)
for v in voice:
    y, sr = sf.read(f'{D}/vo/{v["id"]}.wav'); y = y if y.ndim == 1 else y.mean(1); y = soxr.resample(y, sr, SR)
    fr = y[:len(y) // 480 * 480].reshape(-1, 480); e = np.sqrt((fr ** 2).mean(1)); y = y / (np.sqrt((fr[e > np.percentile(e, 60) * .35] ** 2).mean()) + 1e-9) * .1
    add(voc, y.astype(np.float32), v['t'], 1.0, 0); g[int(v['t'] * SR):int((v['t'] + len(y) / SR) * SR)] = .4
mus *= uniform_filter1d(g, int(.5 * SR))[:, None]
out = mus * 14 + fx * .7 + voc; tail = int(2 * SR); out[-tail:] *= np.linspace(1, 0, tail)[:, None]
out = np.stack([limit(out[:, c], .5) for c in range(2)], 1); sf.write(f'{D}/mix.wav', out.astype(np.float32), SR); print('mix ok')
