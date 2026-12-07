"""Works Town thumbnail style v1 (Dec 2026).
Words: Anton, Bone with one word in bright brass, soft shadow + darkened area behind (no outline).
Caption: coal box with a small brass tally tag on the left, stamp face (TeX Gyre Adventor Bold), tracked.
Badge: tag + WORKS TOWN plate, top right. Bottom right stays clear (video length).
Same functions as Mill Town's mt_style.py: load, crop169, cropbox, pop, grad, words, caption, finish."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps, ImageFilter
UP = '/mnt/user-data/uploads/'
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
STAMP = '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreadventor-bold.otf'
BRASS = (227, 182, 83)     # bright brass, words on photos  #E3B653
TAGB = (186, 143, 72)      # tag brass #BA8F48
WHITE = (238, 231, 216)    # Bone #EEE7D8
INK = (20, 19, 17)         # Coal #141311
W, H = 1280, 720
_here = os.path.dirname(os.path.abspath(__file__))
_bp = next(p for p in (os.path.join(_here, '..', 'brand', 'WorksTown_thumbnail_badge.png'),
                       '/home/claude/kit/brand/WorksTown_thumbnail_badge.png',
                       '/home/claude/kit/WorksTown_thumbnail_badge.png') if os.path.exists(p))
BADGE = Image.open(_bp).convert('RGBA')
BW = BADGE.width


def arr(im): return np.asarray(im).astype(np.float32) / 255
def img(a): return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def load(name): return Image.open(UP + name).convert('RGB')


def crop169(im, x0, y0, w):
    return im.crop((x0, y0, x0 + w, y0 + round(w * 9 / 16))).resize((W, H), Image.LANCZOS)


def cropbox(im, box): return im.crop(box).resize((W, H), Image.LANCZOS)


def pop(im, color=1.12, contrast=1.06):
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(color)).enhance(contrast)


def grad(c, top=0, tmax=0, bottom=150, bmax=140, left=0, lmax=0, right=0, rmax=0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); m = np.zeros((H, W), np.float32)
    if bottom: m = np.maximum(m, bmax / 255 * np.clip((yy - (H - bottom)) / bottom, 0, 1))
    if top: m = np.maximum(m, tmax / 255 * np.clip(1 - yy / top, 0, 1))
    if left: m = np.maximum(m, lmax / 255 * np.clip(1 - xx / left, 0, 1))
    if right: m = np.maximum(m, rmax / 255 * np.clip((xx - (W - right)) / right, 0, 1))
    return img(arr(c) * (1 - m[..., None]))


def words(c, lines, x, y, maxw, start=300, lh=1.0, align='left', halo=0.5):
    """lines: [[(text,colour),...],...]. Fits the widest line to maxw. Anton, upper case."""
    d = ImageDraw.Draw(Image.new('L', (1, 1))); s = start
    while True:
        f = ImageFont.truetype(ANTON, s)
        if max(sum(d.textlength(t, font=f) for t, _ in ln) for ln in lines) <= maxw: break
        s -= 2
    pos = []; yy = y
    for ln in lines:
        lw = sum(d.textlength(t, font=f) for t, _ in ln)
        xx = x if align == 'left' else x + maxw - lw
        for t, col in ln: pos.append((xx, yy, t, col)); xx += d.textlength(t, font=f)
        yy += int(s * lh)
    m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m)
    for xx, yy, t, _ in pos: dm.text((xx, yy), t, font=f, fill=255)
    if halo:
        hm = m.filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(s / 5))
        c = img(arr(c) * (1 - halo * arr(hm)[..., None]))
    sh = m.transform((W, H), Image.AFFINE, (1, 0, -4, 0, 1, -6)).filter(ImageFilter.GaussianBlur(max(3, s / 24)))
    c = img(arr(c) * (1 - 0.85 * arr(sh)[..., None]))
    dc = ImageDraw.Draw(c)
    for xx, yy, t, col in pos: dc.text((xx, yy), t, font=f, fill=col)
    return c, s


def caption(c, text, size=27, track=4):
    d = ImageDraw.Draw(c, 'RGBA'); f = ImageFont.truetype(STAMP, size)
    tw = sum(d.textlength(ch, font=f) + track for ch in text) - track
    h = 56; x0, y0 = 30, H - 30 - h
    d.rectangle((x0, y0, x0 + tw + 82, y0 + h), fill=INK + (232,))
    r = 13; cx, cy = x0 + 30, y0 + h // 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=TAGB)
    d.ellipse((cx - 3, cy - r + 3, cx + 3, cy - r + 9), fill=INK)
    bb = f.getbbox('H'); ty = y0 + (h - (bb[3] - bb[1])) // 2 - bb[1]; xx = x0 + 62
    for ch in text: d.text((xx, ty), ch, font=f, fill=WHITE); xx += d.textlength(ch, font=f) + track
    return c


def finish(c, cap, path):
    c = caption(c, cap); c = c.convert('RGBA'); c.alpha_composite(BADGE, (W - BW - 22, 20))
    c = c.convert('RGB'); c.save(path, quality=92); return c
