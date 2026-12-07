"""Works Town v2: the brass tally tag. Tags, tag rows, the tally board."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

TG = '/usr/share/texmf/fonts/opentype/public/tex-gyre/'
GF = '/usr/share/fonts/truetype/google-fonts/ofl/'
STAMP = TG + 'texgyreadventor-bold.otf'       # letters on the tags
ANTON = GF + 'anton/Anton-Regular.ttf'          # thumbnail headlines

COAL = (20, 19, 17)          # #141311
BRASS = (186, 143, 72)       # #BA8F48  tags (aged brass)
BRASS_LO = (58, 43, 24)      # stamped letters
BRIGHT = (227, 182, 83)      # #E3B653  words on photos
BONE = (238, 231, 216)       # #EEE7D8


def _arr(im): return np.asarray(im).astype(np.float32) / 255


def _img(a): return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def tag(d, text='', seed=0, hole=True, size=0.56, tone=1.0, letter_col=BRASS_LO, font=STAMP, shade=0.16):
    """Round brass tally tag, diameter d. Mostly flat colour, a little wear, thin stamped rim."""
    S = d * 4
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    c = (S - 1) / 2
    r = np.hypot(xx - c, yy - c) / (S / 2)
    base = np.array(BRASS, np.float32) / 255 * tone
    light = ((c - xx) * 0.5 + (c - yy) * 0.85) / S           # -0.7..0.7
    col = base[None, None, :] * (1 + shade * light[..., None])
    rng = np.random.default_rng(seed)
    g = rng.normal(0, 1, (S // 8, S // 8)).astype(np.float32)
    g = np.asarray(Image.fromarray(g).resize((S, S), Image.BICUBIC))
    col = col * (1 + 0.035 * g[..., None])
    ring = ((r > 0.835) & (r < 0.865)).astype(np.float32)[..., None]
    col = col * (1 - 0.30 * ring)
    img = _img(col)
    a = Image.new('L', (S, S), 0)
    da = ImageDraw.Draw(a)
    da.ellipse((0, 0, S - 1, S - 1), fill=255)
    if hole:
        hr, hy = S * 0.07, S * 0.13
        da.ellipse((c - hr, hy - hr, c + hr, hy + hr), fill=0)
    if text:
        f = ImageFont.truetype(font, int(S * size))
        m = Image.new('L', (S, S), 0)
        dm = ImageDraw.Draw(m)
        bb = dm.textbbox((0, 0), text, font=f, anchor='ls')
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        cy = S * (0.55 if hole else 0.5)
        dm.text((c - tw / 2 - bb[0], cy + th / 2), text, font=f, fill=255, anchor='ls')
        img = Image.composite(Image.new('RGB', (S, S), tuple(int(v * tone) for v in letter_col)), img, m)
    img = img.convert('RGBA')
    img.putalpha(a)
    return img.resize((d, d), Image.LANCZOS)


def nail(dr, x, y, r, col=(58, 54, 48)):
    dr.ellipse((x - r, y - r, x + r, y + r), fill=col)
    dr.ellipse((x - r * 0.45, y - r * 0.6, x + r * 0.1, y - r * 0.05), fill=(92, 86, 78))


def hang(canvas, t, x, y_nail, d, tilt=0.0, shadow=True):
    """Hang tag t (diameter d) so its hole sits on a nail at (x, y_nail)."""
    if tilt:
        p = int(d * 0.1)
        big = Image.new('RGBA', (d + 2 * p, d + 2 * p), (0, 0, 0, 0)); big.alpha_composite(t, (p, p))
        t = big.rotate(tilt, resample=Image.BICUBIC, center=(p + d / 2, p + d * 0.13))
        x, y_nail = x, y_nail
        top = int(y_nail - d * 0.13 - p); left = int(x - d / 2 - p)
    else:
        top = int(y_nail - d * 0.13); left = int(x - d / 2)
    if shadow:
        sh = Image.new('RGBA', t.size, (0, 0, 0, 0))
        sh.putalpha(t.split()[3].point(lambda v: int(v * 0.55)))
        sh = sh.filter(ImageFilter.GaussianBlur(d * 0.04))
        canvas.alpha_composite(sh, (left + int(d * 0.03), top + int(d * 0.05)))
    canvas.alpha_composite(t, (left, top))


def tag_row(text, d, gap, word_gap, nails=True, seed=0, tilt=True, empty_hook=True, pad=None):
    """Letters on tags along one rail. A space is an empty hook."""
    n = len(text)
    pad = pad if pad is not None else int(d * 0.12)
    W = int(pad * 2 + n * d + (n - 1) * gap)
    H = int(d * 1.12 + pad * 2)
    cv = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(cv)
    rng = np.random.default_rng(seed)
    y_n = pad + d * 0.13
    x = pad + d / 2
    for i, ch in enumerate(text):
        if nails:
            nail(dr, x, y_n, d * 0.055)
        if ch != ' ':
            t = tag(d, ch, seed=seed + i)
            hang(cv, t, x, y_n, d, tilt=float(rng.uniform(-3.5, 3.5)) if tilt else 0)
        x += d + gap
    return cv
