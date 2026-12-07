"""Thumbnails A/B/C for Works Town Ep. 1 in the locked style (wt_style.py from the brand kit; fonts from klaude/workstown-title/fonts)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); os.chdir(H)
F = os.path.join(H, '..', '..', 'workstown-title', 'fonts')
import wt_style as S, tag as TG
S.ANTON = os.path.join(F, 'Anton-Regular.ttf'); S.STAMP = os.path.join(F, 'texgyreadventor-bold.otf'); S.UP = os.path.join(H, '..', 'raw') + os.sep
TG.STAMP = S.STAMP
from PIL import Image, ImageFilter, ImageEnhance
CAP = 'ELIZABETH, SA · 1955–2017'
def up(path, box=None):   # small archive scans: upscale gently, light unsharp mask
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    im = im.resize((S.W, round(S.W * im.height / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return im
# A — £10 TOWN. on the Housing Trust's ELIZABETH sign, 1958 (NAA, public domain)
a0 = Image.open('../assets/n8275505.jpg').convert('RGB'); a0 = a0.crop((0, 0, a0.width, round(a0.width * 9 / 16 * 1.0))); a = a0.resize((S.W, S.H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
a = ImageEnhance.Contrast(a).enhance(1.1); a = S.grad(a, bottom=360, bmax=245)
a, _ = S.words(a, [[('£10 ', S.BRASS), ('TOWN.', S.WHITE)]], 60, 430, 700, start=220); S.finish(a, CAP, 'out/thumb_A.jpg')
# B — IT WAS OURS. on the Holden Elizabeth plant, 2012 (Orderinchaos, CC BY-SA 3.0)
b = Image.open('../assets/c_plant12.jpg').convert('RGB'); b = S.pop(S.cropbox(b, (0, 180, b.width, 180 + round(b.width * 9 / 16))))
b = S.grad(b, top=320, tmax=150, bottom=200, bmax=150); b, _ = S.words(b, [[('IT WAS ', S.WHITE), ('OURS.', S.BRASS)]], 60, 70, 900, start=220); S.finish(b, CAP, 'out/thumb_B.jpg')
# C — a brass tag stamped 2017 hung over the plant
c = Image.open('../assets/c_plant12.jpg').convert('RGB'); c = S.pop(S.cropbox(c, (0, 150, c.width - 120, 150 + round((c.width - 120) * 9 / 16))), color=.9)
c = S.grad(c, left=760, lmax=200, bottom=200, bmax=150); t = TG.tag(400, '2017', seed=3, size=.34, font=S.STAMP).convert('RGBA'); c = c.convert('RGBA')
sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); m = t.split()[3].filter(ImageFilter.GaussianBlur(14)); sh.paste((0, 0, 0, 170), (128, 168), m); c.alpha_composite(sh); c.alpha_composite(t, (110, 140))
c = c.convert('RGB'); S.finish(c, CAP, 'out/thumb_C.jpg')
print('thumbs A B C')
