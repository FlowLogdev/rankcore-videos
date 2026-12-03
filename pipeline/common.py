import os
PIPE = os.environ.get('PIPE', os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.')
import json, math, sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
TL = json.load(open('tl.json'))
SENT, CHUNKS = TL['sent'], TL['chunks']
AUDIO_LEN = float(open('alen').read()) if os.path.exists('alen') else 60.0
TAIL = 3.0
TOTAL = AUDIO_LEN + TAIL

def C(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
BG = C('0A0F1C'); SURF = C('131C31'); SURF2 = C('1A2642'); LINE = C('2A3A5C')
TXT = C('F3F6FB'); MUT = C('8A9BB8'); CYAN = C('22D3EE'); ORG = C('F59E0B')
RED = C('F43F5E'); GRN = C('34D399'); GLASS = C('1E3354')

FD = '/usr/share/fonts/opentype/inter/'
_fc = {}
def F(size, w='Bold'):
    k = (size, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f'Inter-{w}.otf', size)
    return _fc[k]

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ap(t, t0, d=0.45): return ease((t - t0) / d)
def mix(c, a, base=BG): return tuple(int(base[i] + (c[i] - base[i]) * a) for i in range(3))

# paragraphs -> scenes
PSTART = {}
for s in SENT: PSTART.setdefault(s['p'], s['t0'])
NP = len(PSTART)
SC = []
for p in range(NP):
    t0 = 0 if p == 0 else PSTART[p] - 0.15
    t1 = TOTAL if p == NP - 1 else PSTART[p + 1] - 0.15
    ss = [s['t0'] - t0 for s in SENT if s['p'] == p]
    SC.append((round(t0 * FPS) / FPS, round(t1 * FPS) / FPS, ss))

class Cv:
    def __init__(s, base):
        s.im = base.copy(); s.d = ImageDraw.Draw(s.im)
    def rr(s, box, r=18, fill=None, out=None, w=3, a=1.):
        if a <= 0.01: return
        x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0: return
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        s.d.rounded_rectangle(box, r, fill=mix(fill, a) if fill else None,
                              outline=mix(out, a) if out else None, width=w)
    def ln(s, pts, c, w=3, a=1.):
        if a > 0.01: s.d.line(pts, fill=mix(c, a), width=w)
    def el(s, box, fill=None, out=None, w=3, a=1.):
        if a > 0.01: s.d.ellipse(box, fill=mix(fill, a) if fill else None, outline=mix(out, a) if out else None, width=w)
    def tx(s, xy, t, f, c=TXT, a=1., anc='mm'):
        if a > 0.01: s.d.text(xy, t, font=f, fill=mix(c, a), anchor=anc)
    def tw(s, t, f): return s.d.textlength(t, font=f)
    def segs(s, cy, parts, f, a=1.):
        """parts: list of (text,color); centered line"""
        tot = sum(s.tw(t, f) for t, _ in parts); x = W / 2 - tot / 2
        for t, c in parts:
            s.tx((x, cy), t, f, c, a, 'lm'); x += s.tw(t, f)
    def chip(s, cx, cy, label, c, a=1., f=None, pad=22, h=58, fill=None):
        f = f or F(28, 'Bold'); w = s.tw(label, f) + pad * 2
        s.rr((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=fill or mix(c, .16), out=c, w=3, a=a)
        s.tx((cx, cy + 1), label, f, c, a)
        return w

def make_base():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 60):
        for x in range(30, W, 60):
            d.point((x, y), fill=C('172238'))
    return im
BASE = make_base()

# ---------- reusable pieces ----------
def title(cv, tl, items):
    """items: list of (t_start, lines) lines=[[(text,color),...],...]; crossfade"""
    cur = None; prev = None
    for i, (ts, lines) in enumerate(items):
        if tl >= ts: prev, cur = cur, (ts, lines)
    if cur is None: cur = items[0]
    p = ap(tl, cur[0], .4) if cur[0] > 0 else ap(tl, 0, .4)
    def draw(lines, a, dy):
        f = F(60, 'ExtraBold')
        y0 = 300 - (len(lines) - 1) * 40
        for i, ln in enumerate(lines): cv.segs(y0 + i * 80 + dy, ln, f, a)
    if prev is not None and p < 1: draw(prev[1], 1 - p, -20 * p)
    draw(cur[1], p, 24 * (1 - p))

def server_box(cv, cx, cy, w, h, a=1., glow=0.):
    x0, y0 = cx - w / 2, cy - h / 2
    cv.rr((x0, y0, x0 + w, y0 + h), 20, fill=SURF2, out=mix(CYAN, .35 + .65 * glow), w=4, a=a)
    for i in range(int((w - 160) / 22)):
        x = x0 + 40 + i * 22
        cv.ln([(x, y0 + 30), (x, y0 + h - 30)], LINE, 4, a)
    for j in range(3):
        cv.el((x0 + w - 90 + j * 0, y0 + 28 + j * 30, x0 + w - 74, y0 + 44 + j * 30), fill=[GRN, CYAN, ORG][j], a=a)

def building(cv, cx, top, w, floors, cols, fh=150, a=1., grow=1., unit=None, hw=1., hyper=0., hwglow=0., roof=True):
    hwh = 120; hyh = 56 if hyper > 0 else 0
    x0, x1 = cx - w / 2, cx + w / 2
    by = top + floors * fh  # bottom of apartments
    nf = math.ceil(grow * floors - 1e-6)
    ty = by - nf * fh
    if nf > 0:
        cv.rr((x0, ty - 14, x1, by + 4), 10, fill=SURF, out=LINE, w=3, a=a)
        if roof:
            cv.rr((x0 - 16, ty - 26, x1 + 16, ty - 8), 6, fill=SURF2, out=LINE, w=3, a=a)
            cv.ln([(x1 - 70, ty - 26), (x1 - 70, ty - 80)], LINE, 4, a)
            cv.el((x1 - 80, ty - 94, x1 - 60, ty - 74), fill=ORG, a=a)
    pad = 22; uw = (w - pad * (cols + 1)) / cols
    k = 0
    for r in range(floors):
        fy = by - (r + 1) * fh
        if r >= nf: break
        for c in range(cols):
            ux = x0 + pad + c * (uw + pad); box = (ux, fy + 16, ux + uw, fy + fh - 10)
            st = unit(k, r, c, box) if unit else None
            if st is None:
                cv.rr(box, 10, fill=GLASS, out=LINE, w=2, a=a * .8)
            else:
                st(cv, box, a)
            k += 1
        if r > 0 or True:
            cv.ln([(x0 + 6, fy + 4), (x1 - 6, fy + 4)], LINE, 2, a * .7)
    # hypervisor band
    if hyper > 0:
        hy = by + 6
        cv.rr((x0 - 10, hy, x1 + 10, hy + hyh), 12, fill=mix(CYAN, .22), out=CYAN, w=3, a=a * hyper)
        cv.tx((cx, hy + hyh / 2 + 1), 'HYPERVISOR  ·  THE LANDLORD', F(28, 'ExtraBold'), CYAN, a * hyper)
    # hardware floor
    if hw > 0:
        hy = by + 6 + (hyh + 8 if hyper > 0 else 0)
        cv.rr((x0 - 20, hy, x1 + 20, hy + hwh), 14, fill=C('0E1526'), out=mix(ORG, .3 + .7 * hwglow), w=4, a=a * hw)
        labs = ['CPU', 'MEMORY', 'DISK']; cw = (w - 80) / 3
        for i, l in enumerate(labs):
            bx = x0 + 20 + i * (cw + 20)
            cv.rr((bx, hy + 22, bx + cw, hy + hwh - 22), 10, fill=SURF2, out=mix(ORG, .25 + .75 * hwglow), w=3, a=a * hw)
            cv.tx((bx + cw / 2, hy + hwh / 2), l, F(28, 'Bold'), mix(ORG, .5 + .5 * hwglow), a * hw)
        return hy + hwh
    return by

def unit_label(text, fill=GLASS, out=LINE, tc=TXT, sub=None, sc=MUT, lit=0.):
    def st(cv, box, a):
        x0, y0, x1, y1 = box
        cv.rr(box, 10, fill=mix(fill, 1) if lit == 0 else mix(CYAN, .18 + .25 * lit), out=out if lit == 0 else CYAN, w=3, a=a)
        cy = (y0 + y1) / 2
        fs = 30
        while fs > 16 and cv.tw(text, F(fs, 'ExtraBold')) > (x1 - x0) - 16: fs -= 2
        if not sub:
            cv.tx(((x0 + x1) / 2, cy), text, F(fs, 'ExtraBold'), tc, a); return
        if sub:
            cv.tx(((x0 + x1) / 2, cy - 16), text, F(30, 'ExtraBold'), tc, a)
            cv.tx(((x0 + x1) / 2, cy + 22), sub, F(22, 'Bold'), sc, a)
        else:
            cv.tx(((x0 + x1) / 2, cy), text, F(30, 'ExtraBold'), tc, a)
    return st

def panel(cv, box, a=1.):
    cv.rr(box, 26, fill=SURF, out=LINE, w=3, a=a)

def bar(cv, x, y, w, h, frac, c, a=1.):
    cv.rr((x, y, x + w, y + h), h / 2, fill=C('0E1526'), out=LINE, w=2, a=a)
    if frac > 0.01: cv.rr((x, y, x + max(h, w * frac), y + h), h / 2, fill=c, a=a)

def check(cv, x, y, c, a=1.):
    cv.ln([(x - 12, y), (x - 3, y + 10), (x + 14, y - 10)], c, 5, a)

VMN = 'ABCDEFGHIJKL'


_LE = Image.open(os.path.join(PIPE,'logo','emblem.png')); _LE = _LE.resize((int(_LE.width * 116 / _LE.height), 116), Image.LANCZOS)
_LF = Image.open(os.path.join(PIPE,'logo','full.png')); _LF = _LF.resize((560, int(_LF.height * 560 / _LF.width)), Image.LANCZOS)
def paste_logo(cv, img, x, y, a=1.):
    if a <= 0.01: return
    m = img.getchannel('A')
    if a < 1: m = m.point(lambda v: int(v * a))
    cv.im.paste(img, (int(x), int(y)), m)
