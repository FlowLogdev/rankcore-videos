# ---------- QR maker ----------
CHIP = 'PYTHON · PART 1'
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
        elif tok in ('import', 'from', 'if', 'is', 'not'): c = VIO
        elif tok in ('True', 'False', 'None'): c = PINK
        elif tok in ('print', 'type', 'int', 'float', 'str', 'bool', 'round', 'input', 'Decimal'): c = CYAN
        elif _re.match(r'^[\d.]+$', tok): c = ORG
        else: c = C('dbe4f0')
        cv.tx((x, y), tok, f, c, a, 'lm'); x += cv.tw(tok, f)

def wf(p, sub, nth=0):
    hits = [x for x in TOKS if x['p'] == p and sub in x['w'].lower()]
    if not hits: print('MISSING', p, sub); return ps(p) + .5
    return hits[min(nth, len(hits) - 1)]['t0']

def output(cv, box, a, rows, t, name='python3 variables.py'):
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

TT = [(0, 'PYTHON ', 'CRASH COURSE', CYAN), (ps(1), 'VARIABLES', '', CYAN), (ps(2), 'THE 4 ', 'TYPES', GOLD),
      (ps(3), 'DYNAMIC ', 'TYPING', CYAN), (ps(4), 'TRAP 1 · ', 'STRINGS', RED), (ps(5), 'TRAP 2 · ', 'DIVISION', RED),
      (ps(6), 'TRAP 3 · ', 'FLOATS', RED), (ps(7), 'NO VALUE · ', 'None', PINK), (ps(8), 'PART 1 ', 'RECAP', GRN)]
def titles():
    return [(t0, [[(a, TXT if b else c), (b, c)]] if b else [[(a, c)]]) for t0, a, b, c in TT]

TYPES = [('int', '29', INTC, 'whole number'), ('float', '19.99', FLTC, 'decimal'), ('str', '"Ana"', STRC, 'text in quotes'), ('bool', 'True  False', BOLC, 'yes / no')]

def mk(idx):
    def scene(cv, tl, ss):
        t = tl + SC[idx][0]
        if idx < 9:
            title(cv, t, titles())
            panel(cv, (60, 440, 1020, 1500))
        if idx == 0:
            q = ap(t, .2, .4)
            cv.rr((390, 500, 690, 590), 45, fill=CYAN, a=q)
            cv.tx((540, 546), 'PART 1', F(52, 'Black'), BG, q)
            qv = ap(t, ps(0, 1) - .2, .35)
            cv.tx((540, 690), 'Variables & Types', F(70, 'Black'), TXT, qv)
            for k, (nm, ex, c, _) in enumerate(TYPES):
                qk = ap(t, wf(0, 'four') + k * .22, .3)
                typecard(cv, 95 + k * 225, 790, 205, 170, nm, ex.split()[0], c, qk)
            qt = ap(t, wf(0, 'traps') - .2, .3)
            cv.tx((540, 1050), '3 traps that catch every beginner', F(36, 'Black'), RED, qt)
            for k, s_ in enumerate(['"5" + "5"', '7 / 2', '0.1 + 0.2']):
                qk = ap(t, wf(0, 'traps') + k * .25, .3)
                y = 1140 + k * 110
                cv.rr((200, y - 42, 880, y + 42), 22, fill=mix(RED, .12), out=RED, w=3, a=qk)
                codeline(cv, 260, y, s_, qk, 34)
                cv.tx((820, y), '?', F(40, 'Black'), RED, qk)
            return
        if idx == 1:
            q = ap(t, ps(1), .35)
            cv.rr((130, 520, 420, 640), 24, fill=mix(CYAN, .14), out=CYAN, w=3, a=q)
            cv.tx((275, 580), 'name', FM(44, True), CYAN, q)
            qa = ap(t, wf(1, 'points') - .1, .35)
            arrow(cv, 440, 580, 440 + 160 * qa, GOLD, qa, 6)
            cv.rr((640, 520, 950, 640), 24, fill=mix(GOLD, .14), out=GOLD, w=3, a=ap(t, wf(1, 'value') - .1, .3))
            cv.tx((795, 580), '"Ana"', FM(44, True), GOLD, ap(t, wf(1, 'value') - .1, .3))
            cv.tx((275, 670), 'label', F(26, 'Bold'), MUT, q)
            cv.tx((795, 670), 'value', F(26, 'Bold'), MUT, ap(t, wf(1, 'value') - .1, .3))
            for k, (s_, w_) in enumerate([('let x', 'let'), ('var x', 'var'), ('String x', 'type')]):
                qk = ap(t, wf(1, w_, 1 if w_ == 'type' else 0) - .1, .3) if w_ != 'type' else ap(t, wf(1, 'declaration') - .3, .3)
                x = 110 + k * 300
                cv.rr((x, 730, x + 260, 820), 20, fill=mix(RED, .12), out=RED, w=3, a=qk)
                cv.tx((x + 115, 775), s_, FM(32, True), MUT, qk)
                xmark(cv, x + 225, 775, RED, qk, 13)
            L = [('name = "Ana"', ps(1, 2) - .1), ('is_admin = False', wf(1, 'snake') - .2)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 870, 990, 1110), ap(t, ps(1, 2) - .3, .3), 'variables.py', 'py', L, t, act, 32)
            qc = ap(t, wf(1, 'sensitive') - .3, .3)
            cv.rr((90, 1160, 520, 1270), 22, fill=mix(VIO, .14), out=VIO, w=3, a=qc)
            cv.tx((305, 1197), 'Name  !=  name', FM(32, True), TXT, qc)
            cv.tx((305, 1243), 'case sensitive', F(24, 'Bold'), VIO, qc)
            qs = ap(t, wf(1, 'snake') - .2, .3)
            cv.rr((560, 1160, 990, 1270), 22, fill=mix(GRN, .14), out=GRN, w=3, a=qs)
            cv.tx((775, 1197), 'is_admin', FM(34, True), TXT, qs)
            cv.tx((775, 1243), 'snake_case', F(24, 'Bold'), GRN, qs)
            cv.tx((540, 1380), 'no keyword, no type: just  name = value', F(30, 'Bold'), MUT, ap(t, ps(1, 2) + .8, .3))
            return
        if idx == 2:
            keys = ['int', 'float', 'str', 'bool']
            for k, (nm, ex, c, desc) in enumerate(TYPES):
                qk = ap(t, wf(2, keys[k]) - .15, .3)
                y = 490 + k * 205
                cv.rr((90, y, 990, y + 180), 24, fill=mix(c, .12), out=c, w=3, a=qk)
                cv.tx((130, y + 90), nm, FM(54, True), c, qk, 'lm')
                cv.tx((400, y + 90), ex, FM(44, True), TXT, qk, 'lm')
                cv.tx((960, y + 90), desc, F(30, 'Bold'), MUT, qk, 'rm')
            qc = ap(t, wf(2, 'capital') - .1, .3)
            y = 490 + 3 * 205 + 90
            if qc > 0:
                f = FM(44, True)
                for xx in (400, 400 + cv.tw('True  ', f)):
                    cv.ln([(xx, y + 34), (xx + cv.tw('T', f), y + 34)], GOLD, 6, qc)
            note(cv, 1400, 'capital T, capital F   ·   true  ->  NameError', GOLD, qc, 30, 100)
            return
        if idx == 3:
            L = [('age = 29', ps(3) - .1), ('print(type(age))', ps(3, 1) - .1), ('age = "29"', ps(3, 2) - .1), ('print(type(age))', ps(3, 3) - .4)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 790), 1, 'variables.py', 'py', L, t, act, 28)
            output(cv, (90, 830, 990, 1050), ap(t, ps(3, 1) + .4, .3), [("<class 'int'>", ps(3, 1) + .9, INTC, None), ("<class 'str'>", ps(3, 3), STRC, None)], t)
            cv.chip(540, 1150, 'DYNAMIC TYPING', GOLD, ap(t, ps(3, 4) - .1, .3), F(40, 'Black'), h=80)
            note(cv, 1310, 'flexible, but bugs sneak in', RED, ap(t, wf(3, 'bugs') - .3, .3), 34, 110)
            return
        if idx == 4:
            L = [('# input() always returns a str', ps(4, 1) - .1), ('print("5" + "5")', ps(4, 2) - .1), ('print(int("5") + 5)', ps(4, 4) - .1)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 740), 1, 'variables.py', 'py', L, t, act, 28)
            output(cv, (90, 780, 990, 1000), ap(t, ps(4, 2) + .5, .3), [('55', wf(4, '55') - .1, RED, 'bad'), ('10', wf(4, '10') - .1, GRN, 'ok')], t)
            qn = ap(t, wf(4, '55') + .2, .3)
            cv.tx((540, 1070), '+ on two strings glues them together', F(32, 'Bold'), RED, qn)
            cv.chip(540, 1190, 'convert first:  int()   float()   str()', GRN, ap(t, ps(4, 3) - .1, .3), F(32, 'Black'), h=76)
            note(cv, 1350, 'input() and files  ->  always str', GOLD, ap(t, ps(4, 1), .3), 32, 100)
            return
        if idx == 5:
            L = [('print(7 / 2)', ps(5, 2) - .1), ('print(7 // 2)', ps(5, 4) - .1)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 680), 1, 'variables.py', 'py', L, t, act, 32)
            output(cv, (90, 720, 990, 940), ap(t, ps(5, 2) + .4, .3), [('3.5', wf(5, '3.5') - .1, FLTC, None), ('3', wf(5, '3.', 1) if False else ps(5, 5) + 1.0, INTC, 'ok')], t)
            q1 = ap(t, wf(5, 'float') - .3, .3)
            cv.rr((90, 1000, 520, 1200), 24, fill=mix(FLTC, .12), out=FLTC, w=3, a=q1)
            cv.tx((305, 1060), '/', FM(64, True), FLTC, q1)
            cv.tx((305, 1140), 'always a float', F(32, 'Black'), TXT, q1)
            q2 = ap(t, ps(5, 4) - .1, .3)
            cv.rr((560, 1000, 990, 1200), 24, fill=mix(GRN, .12), out=GRN, w=3, a=q2)
            cv.tx((775, 1060), '//', FM(64, True), GRN, q2)
            cv.tx((775, 1140), 'floor division', F(32, 'Black'), TXT, q2)
            cv.tx((540, 1300), 'even 6 / 2 gives 3.0', FM(32, True), MUT, ap(t, wf(5, 'float') + .6, .3))
            return
        if idx == 6:
            L = [('print(0.1 + 0.2)', ps(6, 1) - .1), ('print(round(0.1 + 0.2, 2))', ps(6, 3) - .1),
                 ('from decimal import Decimal', wf(6, 'decimal') - .4), ('print(Decimal("0.1") + Decimal("0.2"))', wf(6, 'decimal') - .1)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 790), 1, 'variables.py', 'py', L, t, act, 24)
            output(cv, (90, 830, 990, 1110), ap(t, ps(6, 2) - .2, .3),
                   [('0.30000000000000004', ps(6, 2) + .2, RED, 'bad'), ('0.3', wf(6, 'display') - .2, GRN, 'ok'), ('0.3', wf(6, 'money') - .3, GRN, 'ok')], t)
            qb = ap(t, wf(6, 'binary') - .2, .3)
            cv.tx((540, 1170), 'floats are binary approximations', F(32, 'Bold'), RED, qb)
            q1 = ap(t, wf(6, 'display') - .3, .3)
            cv.rr((90, 1230, 520, 1400), 24, fill=mix(CYAN, .12), out=CYAN, w=3, a=q1)
            cv.tx((305, 1285), 'round()', FM(40, True), CYAN, q1)
            cv.tx((305, 1350), 'for display', F(30, 'Black'), TXT, q1)
            q2 = ap(t, wf(6, 'money') - .3, .3)
            cv.rr((560, 1230, 990, 1400), 24, fill=mix(GOLD, .12), out=GOLD, w=3, a=q2)
            cv.tx((775, 1285), 'Decimal("0.1")', FM(34, True), GOLD, q2)
            cv.tx((775, 1350), 'for money (pass strings)', F(26, 'Black'), TXT, q2)
            return
        if idx == 7:
            L = [('result = None', ps(7) - .1), ('if result is None:', ps(7, 1) - .1), ('    print("no value yet")', ps(7, 1) + .4)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 740), 1, 'variables.py', 'py', L, t, act, 30)
            output(cv, (90, 780, 990, 920), ap(t, ps(7, 1) + .9, .3), [('no value yet', ps(7, 1) + 1.1, GRN, None)], t)
            q1 = ap(t, wf(7, 'none', 1) - .2, .3)
            cv.rr((90, 990, 520, 1160), 24, fill=mix(GRN, .12), out=GRN, w=3, a=q1)
            cv.tx((280, 1075), 'is None', FM(44, True), TXT, q1); check(cv, 470, 1075, GRN, q1)
            q2 = ap(t, wf(7, 'double') - .2, .3)
            cv.rr((560, 990, 990, 1160), 24, fill=mix(RED, .12), out=RED, w=3, a=q2)
            cv.tx((750, 1075), '== None', FM(44, True), MUT, q2); xmark(cv, 940, 1075, RED, q2, 14)
            cv.tx((540, 1260), 'None = "no value at all"', FM(34, True), PINK, ap(t, ps(7) + .5, .3))
            return
        if idx == 8:
            for k, (nm, ex, c, _) in enumerate(TYPES):
                typecard(cv, 95 + k * 225, 490, 205, 160, nm, ex.split()[0], c, ap(t, ps(8) + k * .15, .3))
            for k, (a_, b_) in enumerate([('"5" + "5"', '"55"  ->  int() first'), ('7 / 2', '3.5  ->  // for 3'), ('0.1 + 0.2', 'round() or Decimal')]):
                qk = ap(t, ps(8) + .6 + k * .25, .3)
                y = 730 + k * 105
                cv.rr((90, y - 42, 990, y + 42), 20, fill=SURF2, out=LINE, w=2, a=qk)
                codeline(cv, 120, y, a_, qk, 30)
                cv.tx((960, y), b_, F(28, 'Bold'), GRN, qk, 'rm')
            qn = ap(t, wf(8, 'strings') - .3, .3)
            cv.chip(540, 1100, 'NEXT  ·  PART 2: STRINGS', CYAN, qn, F(38, 'Black'), h=84)
            qs = ap(t, wf(8, 'save') - .2, .3)
            cv.rr((250, 1230, 830, 1340), 55, fill=GOLD, a=qs)
            cv.tx((540, 1285), 'Run it + save this', F(40, 'Black'), BG, qs)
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
