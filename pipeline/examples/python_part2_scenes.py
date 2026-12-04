# ---------- QR maker ----------
CHIP = 'PYTHON · PART 2'
GOLD = C('F5B544'); VIO = C('A78BFA'); BLUE = C('60A5FA'); PINK = C('F472B6'); TERM = C('05080F')
TOKS = TL['toks']
def wg(p, word, nth=0):
    hits = [x for x in TOKS if x['p'] == p and x['w'].lower().strip(',.?:!"') == word.strip(',.?:!"')]
    if not hits: print('MISSING', p, word); return ps(p) + .5
    return hits[min(nth, len(hits) - 1)]['t0']
def ps(p, k=0):
    L = [s['t0'] for s in SENT if s['p'] == p]; return L[min(k, len(L) - 1)]
MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
MONOR = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
_mc = {}
def FM(s, b=True):
    k = (s, b)
    if k not in _mc: _mc[k] = ImageFont.truetype(MONOB if b else MONOR, s)
    return _mc[k]
NOFADE = set()
def xmark(cv, x, y, c, a=1., s=14):
    cv.ln([(x - s, y - s), (x + s, y + s)], c, 6, a); cv.ln([(x - s, y + s), (x + s, y - s)], c, 6, a)
def lock(cv, cx, cy, c, a=1., s=1., open_=0.):
    if a <= .01: return
    cv.d.arc((cx - 34 * s, cy - 70 * s - 40 * open_ * s, cx + 34 * s, cy - 2 * s - 40 * open_ * s), 180, 360, fill=mix(c, a), width=int(10 * s))
    cv.ln([(cx - 34 * s + 5 * s, cy - 36 * s - 40 * open_ * s), (cx - 34 * s + 5 * s, cy - 20 * s - 40 * open_ * s)], c, int(10 * s), a)
    if open_ < .5: cv.ln([(cx + 34 * s - 5 * s, cy - 36 * s), (cx + 34 * s - 5 * s, cy - 20 * s)], c, int(10 * s), a)
    cv.rr((cx - 50 * s, cy - 22 * s, cx + 50 * s, cy + 52 * s), 12 * s, fill=c, a=a)
    cv.el((cx - 9 * s, cy + 6 * s, cx + 9 * s, cy + 24 * s), fill=BG, a=a)
def finger(cv, cx, cy, c, a=1., s=1.):
    if a <= .01: return
    for k in range(6):
        r = (14 + k * 12) * s
        cv.d.arc((cx - r, cy - r * 1.25, cx + r, cy + r * 1.25), 200 - k * 4, 340 + k * 4, fill=mix(c, a), width=int(6 * s))
        cv.d.arc((cx - r, cy - r * 1.25, cx + r, cy + r * 1.25), 20, 160 - k * 10, fill=mix(c, a), width=int(6 * s))
def key(cv, cx, cy, c, a=1., s=1.):
    cv.el((cx - 26 * s, cy - 26 * s, cx + 26 * s, cy + 26 * s), out=c, w=int(9 * s), a=a)
    cv.ln([(cx + 24 * s, cy), (cx + 90 * s, cy)], c, int(9 * s), a)
    cv.ln([(cx + 70 * s, cy), (cx + 70 * s, cy + 20 * s)], c, int(8 * s), a)
    cv.ln([(cx + 86 * s, cy), (cx + 86 * s, cy + 16 * s)], c, int(8 * s), a)
def arrow(cv, x0, y, x1, c, a=1., w=5):
    cv.ln([(x0, y), (x1, y)], c, w, a); d = 1 if x1 > x0 else -1
    cv.ln([(x1, y), (x1 - 16 * d, y - 12)], c, w, a); cv.ln([(x1, y), (x1 - 16 * d, y + 12)], c, w, a)
def varrow(cv, x, y0, y1, c, a=1., w=5):
    cv.ln([(x, y0), (x, y1)], c, w, a); cv.ln([(x, y1), (x - 12, y1 - 16)], c, w, a); cv.ln([(x, y1), (x + 12, y1 - 16)], c, w, a)
def term(cv, box, a, name='terminal'):
    x0, y0, x1, y1 = box
    cv.rr(box, 18, fill=TERM, out=LINE, w=2, a=a)
    for k, c in enumerate([RED, GOLD, GRN]):
        cv.el((x0 + 22 + k * 28, y0 + 16, x0 + 38 + k * 28, y0 + 32), fill=c, a=a)
    cv.tx((x0 + 120, y0 + 24), name, FM(18, False), MUT, a, 'lm')


import re as _re
PYC = C('3776AB'); PYY = C('FFD43B'); JSY = C('F7DF1E')
KWS = {'import', 'let', 'const', 'print', 'console', 'log', 'Math'}
def codeline(cv, x, y, s, a=1., size=30, n=None):
    f = FM(size)
    if n is not None: s = s[:n]
    for tok in _re.findall(r'#.*$|//.*$|"[^"]*"?|\'[^\']*\'?|\w+|\s+|.', s):
        if tok.startswith('#') or tok.startswith('//'): c = C('64748b')
        elif tok[:1] in '"\'': c = GOLD
        elif tok in ('import', 'let', 'const'): c = VIO
        elif tok in ('print', 'log', 'floor', 'random', 'randint'): c = CYAN
        elif tok in ('Math', 'console'): c = PINK
        elif _re.match(r'^\d+$', tok): c = ORG
        else: c = C('dbe4f0')
        cv.tx((x, y), tok, f, c, a, 'lm'); x += cv.tw(tok, f)
def editor(cv, box, a, fname, lang, lines, t, active=None, size=30):
    x0, y0, x1, y1 = box
    cv.rr(box, 20, fill=C('05080f'), out=LINE, w=2, a=a)
    for k, c in enumerate([RED, GOLD, GRN]): cv.el((x0 + 22 + k * 28, y0 + 16, x0 + 38 + k * 28, y0 + 32), fill=c, a=a)
    lc = PYC if lang == 'py' else JSY
    cv.rr((x0 + 120, y0 + 8, x0 + 120 + cv.tw(fname, FM(20, True)) + 30, y0 + 40), 8, fill=mix(lc, .25), a=a)
    cv.tx((x0 + 135, y0 + 24), fname, FM(20, True), TXT, a, 'lm')
    for i, (s, tc) in enumerate(lines):
        y = y0 + 90 + i * (size + 30)
        if t < tc: continue
        if active == i: cv.rr((x0 + 6, y - size * .9, x1 - 6, y + size * .9), 8, fill=mix(lc, .16), a=a)
        cv.tx((x0 + 28, y), str(i + 1), FM(size - 6), C('475569'), a, 'lm')
        n = int(clamp((t - tc) / max(.4, len(s) * .03)) * len(s))
        codeline(cv, x0 + 70, y, s, a, size, n)
def dice(cv, cx, cy, v, a=1., s=1., c=TXT, spin=0.):
    r = 70 * s
    cv.rr((cx - r, cy - r, cx + r, cy + r), int(22 * s), fill=c, a=a)
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[v]
    for px, py in P:
        x, y = cx + px * 36 * s, cy + py * 36 * s
        cv.el((x - 11 * s, y - 11 * s, x + 11 * s, y + 11 * s), fill=BG, a=a)
def chipbox(cv, t, tc, s_, c, y=1400):
    q = ap(t, tc, .3)
    cv.rr((90, y - 60, 990, y + 60), 24, fill=mix(c, .16), out=c, w=3, a=q)
    cv.tx((540, y), s_, F(32, 'Black'), TXT, q)
def numline(cv, t, x0, x1, y, lo, hi, a, ticks, marker=None, mlabel=None, openend=False, ints=None, c=CYAN):
    cv.ln([(x0, y), (x1, y)], MUT, 4, a)
    for v in ticks:
        x = x0 + (x1 - x0) * (v - lo) / (hi - lo)
        cv.ln([(x, y - 12), (x, y + 12)], MUT, 3, a); cv.tx((x, y + 40), str(v), F(26, 'Bold'), TXT, a)
    if openend:
        cv.el((x1 - 13, y - 13, x1 + 13, y + 13), fill=BG, out=RED, w=4, a=a)
        cv.tx((x1, y - 45), 'never', F(22, 'Black'), RED, a)
    if ints:
        for v in ints:
            x = x0 + (x1 - x0) * (v - lo) / (hi - lo)
            cv.el((x - 14, y - 14, x + 14, y + 14), fill=c, a=a)
    if marker is not None:
        x = x0 + (x1 - x0) * (marker - lo) / (hi - lo)
        cv.el((x - 15, y - 15, x + 15, y + 15), fill=GOLD, a=a)
        cv.tx((x, y - 48), mlabel, FM(30, True), GOLD, a)



# ---------- Python Part 1: variables and types ----------
INTC = ORG; FLTC = CYAN; STRC = GOLD; BOLC = VIO
def codeline(cv, x, y, s, a=1., size=30, n=None):
    f = FM(size)
    if n is not None: s = s[:n]
    for tok in _re.findall(r'#.*$|"[^"]*"?|\'[^\']*\'?|\w+|\s+|.', s):
        if tok.startswith('#'): c = C('64748b')
        elif tok[:1] in '"\'': c = GOLD
        elif tok in ('import', 'from', 'if', 'is', 'not', 'in', 'f'): c = VIO
        elif tok in ('True', 'False', 'None'): c = PINK
        elif tok in ('print', 'type', 'int', 'float', 'str', 'bool', 'round', 'input', 'len', 'upper', 'lower', 'strip', 'replace', 'split', 'join'): c = CYAN
        elif _re.match(r'^[\d.]+$', tok): c = ORG
        else: c = C('dbe4f0')
        cv.tx((x, y), tok, f, c, a, 'lm'); x += cv.tw(tok, f)

def wf(p, sub, nth=0):
    hits = [x for x in TOKS if x['p'] == p and sub in x['w'].lower()]
    if not hits: print('MISSING', p, sub); return ps(p) + .5
    return hits[min(nth, len(hits) - 1)]['t0']

def output(cv, box, a, rows, t, name='python3 strings.py'):
    """rows: (text, tc, color, mark) mark in (None,'ok','bad')"""
    term(cv, box, a, name)
    x0, y0, x1, y1 = box
    for j, (s_, tc, c, mk_) in enumerate(rows):
        q = ap(t, tc, .25)
        y = y0 + 85 + j * 62
        cv.tx((x0 + 34, y), s_, FM(34, True), c, q, 'lm')
        if mk_ == 'ok': check(cv, x1 - 60, y, GRN, q)
        if mk_ == 'bad': xmark(cv, x1 - 60, y, RED, q, 14)

def note(cv, y, s_, c, q, size=34, h=110):
    cv.rr((90, y - h / 2, 990, y + h / 2), 24, fill=mix(c, .14), out=c, w=3, a=q)
    cv.tx((540, y), s_, F(size, 'Black'), TXT, q)

def typecard(cv, x, y, w, h, nm, ex, c, q):
    cv.rr((x, y, x + w, y + h), 22, fill=mix(c, .14), out=c, w=3, a=q)
    cv.tx((x + w / 2, y + h * .36), nm, FM(44, True), c, q)
    cv.tx((x + w / 2, y + h * .72), ex, FM(30, False), TXT, q)


# ---------- Python Part 2: strings ----------
STRC = GOLD
TT = [(0, 'PYTHON ', 'CRASH COURSE', CYAN), (ps(1), 'F-', 'STRINGS', GOLD), (ps(2), 'INDEXING', '', CYAN),
      (ps(3), 'SLICING', '', CYAN), (ps(4), 'THE BIG ', 'RULE', RED), (ps(5), 'CLEANING ', 'INPUT', GRN),
      (ps(6), 'SPLIT & ', 'JOIN', VIO), (ps(7), 'CONTAINS · ', 'in', PINK), (ps(8), 'PART 2 ', 'RECAP', GRN)]
def titles():
    return [(t0, [[(a, TXT if b else c), (b, c)]] if b else [[(a, c)]]) for t0, a, b, c in TT]
WORD = 'Python'
def strip_(cv, y, a, t, hi=(), pos=True, neg=False, x0=120, bw=130, gap=10, hic=CYAN, word=WORD, dim=()):
    for k, ch in enumerate(word):
        x = x0 + k * (bw + gap)
        on = k in hi
        c = hic if on else LINE
        cv.rr((x, y, x + bw, y + bw), 20, fill=mix(hic, .22) if on else SURF2, out=c, w=4 if on else 2, a=a * (.35 if k in dim else 1))
        cv.tx((x + bw / 2, y + bw / 2), ch, FM(64, True), TXT if not on else hic, a * (.35 if k in dim else 1))
        if pos: cv.tx((x + bw / 2, y + bw + 34), str(k), FM(30, True), ORG, a)
        if neg: cv.tx((x + bw / 2, y - 30), str(k - len(word)), FM(28, True), PINK, a)
def act_of(L, t): return max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])

def mk(idx):
    def scene(cv, tl, ss):
        t = tl + SC[idx][0]
        if idx < 9:
            title(cv, t, titles())
            panel(cv, (60, 440, 1020, 1500))
        if idx == 0:
            q = ap(t, .2, .4)
            cv.rr((390, 500, 690, 590), 45, fill=CYAN, a=q)
            cv.tx((540, 546), 'PART 2', F(52, 'Black'), BG, q)
            cv.tx((540, 690), 'Strings', F(80, 'Black'), TXT, ap(t, ps(0, 1) - .2, .35))
            strip_(cv, 790, ap(t, ps(0, 1), .4), t, pos=True)
            for k, (lab, w_, c) in enumerate([('f"Hi {name}"', 'build', GOLD), ('lang[0:3]', 'slice', CYAN), ('.strip().lower()', 'clean', GRN)]):
                qk = ap(t, wf(0, w_) - .1, .3)
                y = 1040 + k * 105
                cv.rr((150, y - 42, 930, y + 42), 22, fill=mix(c, .12), out=c, w=3, a=qk)
                codeline(cv, 190, y, lab, qk, 34)
                cv.tx((890, y), w_, F(30, 'Black'), c, qk, 'rm')
            qr = ap(t, wf(0, 'rule') - .2, .3)
            cv.rr((150, 1310, 930, 1410), 26, fill=mix(RED, .16), out=RED, w=3, a=qr)
            cv.tx((540, 1360), '+ the one rule that confuses everyone', F(32, 'Black'), TXT, qr)
            return
        if idx == 1:
            L = [('name = "Ana"', ps(1, 1) - .1), ('print(f"Hi {name}")', ps(1, 2) - .3), ('print("Hi {name}")', ps(1, 3) - .1)]
            editor(cv, (90, 480, 990, 740), 1, 'strings.py', 'py', L, t, act_of(L, t), 30)
            output(cv, (90, 780, 990, 990), ap(t, ps(1, 2), .3), [('Hi Ana', ps(1, 2) + .4, GRN, 'ok'), ('Hi {name}', wf(1, 'braces') - .2, RED, 'bad')], t)
            qf = ap(t, wf(1, 'f', 1) - .1 if False else ps(1, 1) + .3, .3)
            cv.rr((90, 1040, 520, 1220), 24, fill=mix(VIO, .12), out=VIO, w=3, a=qf)
            cv.tx((305, 1100), 'f"..."', FM(54, True), VIO, qf)
            cv.tx((305, 1175), 'f before the quote', F(28, 'Black'), TXT, qf)
            qb = ap(t, wf(1, 'curly') - .1, .3)
            cv.rr((560, 1040, 990, 1220), 24, fill=mix(GOLD, .12), out=GOLD, w=3, a=qb)
            cv.tx((775, 1100), '{ expr }', FM(54, True), GOLD, qb)
            cv.tx((775, 1175), 'any variable or math', F(28, 'Black'), TXT, qb)
            note(cv, 1350, 'forget the f  ->  braces print literally', RED, ap(t, ps(1, 3), .3), 32, 100)
            return
        if idx == 2:
            hi = ()
            if t >= ps(2, 1) - .1: hi = (0,)
            if t >= ps(2, 2) + 1.2: hi = (5,)
            if t >= ps(2, 3) - .1: hi = (0, 1, 2, 3, 4, 5)
            if t >= ps(2, 4) - .1: hi = ()
            cv.tx((540, 510), 'lang = "Python"', FM(40, True), TXT, ap(t, ps(2), .3))
            strip_(cv, 610, ap(t, ps(2), .4), t, x0=110, bw=120, hi=hi, pos=True, neg=t >= ps(2, 2) - .1, hic=PINK if t >= ps(2, 2) + 1.2 and t < ps(2, 3) - .1 else CYAN)
            qg = ap(t, ps(2, 4) - .1, .3)
            if qg > 0:
                x = 110 + 6 * 130
                cv.rr((x, 610, x + 70, 730), 16, out=RED, w=3, a=qg)
                cv.tx((x + 35, 670), '?', FM(50, True), RED, qg); cv.tx((x + 35, 764), '6', FM(30, True), RED, qg)
            rows = [('lang[0]', 'P', ps(2, 1), CYAN, None), ('lang[-1]', 'n', ps(2, 2) + .6, PINK, None),
                    ('len(lang)', '6', ps(2, 3), ORG, None), ('lang[6]', 'IndexError', ps(2, 4) + .4, RED, 'bad')]
            for k, (code, res, tc, c, mk_) in enumerate(rows):
                qk = ap(t, tc, .3)
                y = 900 + k * 110
                cv.rr((90, y - 45, 990, y + 45), 22, fill=SURF2, out=LINE, w=2, a=qk)
                codeline(cv, 130, y, code, qk, 38)
                cv.tx((560, y), '->', FM(34, True), MUT, qk)
                cv.tx((900 if mk_ else 950, y), res, FM(38, True), c, qk, 'rm')
                if mk_: xmark(cv, 950, y, RED, qk, 13)
            note(cv, 1380, 'index starts at 0   ·   -1 is the last one', CYAN, ap(t, ps(2) + 1.5, .3), 32, 100)
            return
        if idx == 3:
            rev = t >= ps(3, 3) + 2.6
            hi = (0, 1, 2) if t >= ps(3, 1) - .1 else ()
            if t >= ps(3, 2) - .1 and not rev: hi = (0, 1, 2)
            cv.tx((540, 510), 'lang = "Python"', FM(40, True), TXT, 1)
            strip_(cv, 600, 1, t, hi=hi if not rev else (), pos=True, dim=(3, 4, 5) if hi and not rev else ())
            qs = ap(t, ps(3, 2) - .1, .3)
            if qs > 0 and not rev:
                x3 = 120 + 3 * 140 - 5
                cv.ln([(x3, 580), (x3, 790)], RED, 5, qs)
                cv.tx((120 + 1.5 * 140 - 5, 830), 'start 0 included', F(26, 'Black'), GRN, qs)
                cv.tx((x3 + 30, 830), 'end 3 excluded', F(26, 'Black'), RED, qs, 'lm')
            L = [('print(lang[0:3])', ps(3, 1) - .1), ('print(lang[:3])', ps(3, 3) - .1), ('print(lang[2:])', ps(3, 3) + .9), ('print(lang[::-1])', wf(3, 'reverses') - .5)]
            editor(cv, (90, 880, 990, 1180), 1, 'strings.py', 'py', L, t, act_of(L, t), 28)
            output(cv, (90, 1210, 990, 1480), ap(t, ps(3, 1) + .5, .3),
                   [('Pyt', ps(3, 1) + .8, CYAN, None), ('Pyt   thon', ps(3, 3) + 1.6, CYAN, None), ('nohtyP', wf(3, 'reverses') + .1, GOLD, 'ok')], t)
            return
        if idx == 4:
            L = [('lang[0] = "J"', ps(4, 2) - .1), ('lang.upper()', ps(4, 3) - .1), ('print(lang)', ps(4, 3) + .8), ('lang = lang.upper()', ps(4, 6) - .1)]
            editor(cv, (90, 480, 990, 780), 1, 'strings.py', 'py', L, t, act_of(L, t), 30)
            output(cv, (90, 810, 990, 1080), ap(t, ps(4, 2) + .3, .3),
                   [("TypeError: 'str' object ...", ps(4, 2) + .6, RED, 'bad'), ('Python', wf(4, 'change') - .1, MUT, 'bad'), ('PYTHON', ps(4, 6) + .6, GRN, 'ok')], t)
            cv.chip(540, 1160, 'STRINGS ARE IMMUTABLE', RED, ap(t, ps(4, 1) - .1, .3), F(40, 'Black'), h=84)
            note(cv, 1330, 'methods return a NEW string  ->  assign it', GRN, ap(t, ps(4, 4) - .1, .3), 32, 110)
            return
        if idx == 5:
            L = [('email = "  Ana@Mail.com \\n"', ps(5, 1) - .4), ('clean = email.strip().lower()', ps(5, 4) - .1),
                 ('print(clean)', ps(5, 4) + 1.0), ('print(clean.replace("mail", "web"))', ps(5, 4) + 2.0)]
            editor(cv, (90, 480, 990, 780), 1, 'strings.py', 'py', L, t, act_of(L, t), 26)
            output(cv, (90, 810, 990, 1020), ap(t, ps(5, 4) + 1.2, .3), [('ana@mail.com', wf(5, 'ana@mail.com') - .1, GRN, 'ok'), ('ana@web.com', wf(5, 'ana@mail.com') + 1.0, CYAN, None)], t)
            for k, (m, d_, tc, c) in enumerate([('.strip()', 'trim both ends', ps(5, 1), GRN), ('.lower()', 'lowercase', ps(5, 2), CYAN), ('.replace(a, b)', 'swap text', wf(5, 'replace()') - .1, GOLD)]):
                qk = ap(t, tc, .3)
                y = 1100 + k * 115
                cv.rr((90, y - 48, 990, y + 48), 22, fill=mix(c, .12), out=c, w=3, a=qk)
                cv.tx((130, y), m, FM(38, True), c, qk, 'lm')
                cv.tx((960, y), d_, F(30, 'Black'), TXT, qk, 'rm')
            return
        if idx == 6:
            L = [('parts = "a,b,c".split(",")', ps(6, 1) - .1), ('print(parts)', ps(6, 1) + .9), ('print("-".join(parts))', ps(6, 3) - .1)]
            editor(cv, (90, 480, 990, 740), 1, 'strings.py', 'py', L, t, act_of(L, t), 28)
            output(cv, (90, 770, 990, 980), ap(t, ps(6, 1) + 1.0, .3), [("['a', 'b', 'c']", ps(6, 1) + 1.3, CYAN, None), ('a-b-c', wf(6, 'a-b-c') - .1, GRN, 'ok')], t)
            q1 = ap(t, ps(6), .3)
            cv.rr((90, 1040, 990, 1170), 24, fill=mix(CYAN, .12), out=CYAN, w=3, a=q1)
            cv.tx((130, 1105), 'str.split(sep)', FM(38, True), CYAN, q1, 'lm'); cv.tx((960, 1105), 'str -> list', F(32, 'Black'), TXT, q1, 'rm')
            q2 = ap(t, ps(6, 2) - .1, .3)
            cv.rr((90, 1200, 990, 1330), 24, fill=mix(VIO, .12), out=VIO, w=3, a=q2)
            cv.tx((130, 1265), 'sep.join(list)', FM(38, True), VIO, q2, 'lm'); cv.tx((960, 1265), 'list -> str', F(32, 'Black'), TXT, q2, 'rm')
            cv.tx((540, 1410), 'join is called on the separator, not the list', F(30, 'Bold'), GOLD, ap(t, wf(6, 'separator') - .2, .3))
            return
        if idx == 7:
            L = [('print("@" in clean)', ps(7, 1) - .1), ('print("ANA" in clean)', ps(7, 2) + .4)]
            editor(cv, (90, 480, 990, 680), 1, 'strings.py', 'py', L, t, act_of(L, t), 32)
            output(cv, (90, 720, 990, 930), ap(t, ps(7, 1) + .4, .3), [('True', wf(7, 'true') - .1, GRN, 'ok'), ('False', wf(7, 'false') - .1, RED, 'bad')], t)
            cv.tx((540, 1010), 'clean = "ana@mail.com"', FM(36, True), MUT, ap(t, ps(7, 1), .3))
            cv.chip(540, 1130, 'in  ->  True / False', PINK, ap(t, ps(7) + .8, .3), F(40, 'Black'), h=84)
            note(cv, 1300, 'case sensitive  ->  .lower() first', GOLD, ap(t, ps(7, 2), .3), 34, 110)
            return
        if idx == 8:
            R = [('f"Hi {name}"', 'build text', GOLD), ('lang[0]  lang[-1]', 'index from 0 / end', CYAN), ('lang[0:3]', 'end excluded', CYAN),
                 ('s = s.upper()', 'immutable: assign', RED), ('.strip().lower()', 'clean input', GRN), ('split / join', 'str <-> list', VIO), ('"@" in s', 'contains', PINK)]
            for k, (a_, b_, c) in enumerate(R):
                qk = ap(t, ps(8) + k * .18, .3)
                y = 510 + k * 92
                cv.rr((90, y - 38, 990, y + 38), 20, fill=SURF2, out=LINE, w=2, a=qk)
                codeline(cv, 120, y, a_, qk, 30)
                cv.tx((960, y), b_, F(28, 'Bold'), c, qk, 'rm')
            cv.chip(540, 1210, 'NEXT  ·  PART 3: LISTS', CYAN, ap(t, wf(8, 'lists') - .3, .3), F(38, 'Black'), h=84)
            qs = ap(t, wf(8, 'save') - .2, .3)
            cv.rr((250, 1320, 830, 1430), 55, fill=GOLD, a=qs)
            cv.tx((540, 1375), 'Run it + save this', F(40, 'Black'), BG, qs)
            return
        q = ap(tl, .1, .6)
        paste_logo(cv, _LF, 540 - _LF.width / 2, 300 + 20 * (1 - q), q)
        cv.tx((540, 900), 'LEARN AI · CODE · CLOUD · DEVOPS', F(32, 'ExtraBold'), TXT, q)
        qf = ap(tl, .2, .4)
        pul = 1 + .025 * math.sin(tl * 5)
        cv.rr((540 - 400 * pul, 980, 540 + 400 * pul, 1220), 40, fill=mix(GOLD, .12), out=GOLD, w=4, a=qf)
        cv.tx((540, 1050), 'FOLLOW US', F(64, 'Black'), TXT, qf)
        cv.tx((540, 1135), 'for more learning', F(40, 'ExtraBold'), CYAN, qf)
        cv.tx((540, 1185), 'EVERY SINGLE DAY', F(34, 'Black'), ORG, ap(t, wg(9, 'single') - .1, .3))
        cv.rr((540 - 230, 1270, 540 + 230, 1360), 45, fill=CYAN, a=ap(tl, .8, .3))
        cv.tx((540, 1316), '@rankcore.ai', F(44, 'ExtraBold'), BG, ap(tl, .8, .3))
    return scene

SCENES = [mk(i) for i in range(10)]
