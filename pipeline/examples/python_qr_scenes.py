# ---------- QR maker ----------
CHIP = 'PYTHON · PROJECT'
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


from PIL import Image as _I
_QRC = {}
def qrimg(name, size):
    k = (name, size)
    if k not in _QRC:
        im = _I.open(f'qr_{name}.png').convert('RGB').resize((size, size), _I.NEAREST)
        _QRC[k] = im.convert('RGBA')
    return _QRC[k]
def qr(cv, name, cx, cy, size, a=1., label=None, c=CYAN):
    if a <= .01: return
    pad = 18
    cv.rr((cx - size / 2 - pad, cy - size / 2 - pad, cx + size / 2 + pad, cy + size / 2 + pad), 22, fill=C('ffffff'), out=c, w=4, a=a)
    im = qrimg(name, int(size))
    paste_logo(cv, im, cx - size / 2, cy - size / 2, a)
    if label: cv.tx((cx, cy + size / 2 + pad + 36), label, F(28, 'Black'), c, a)
def phone(cv, cx, cy, a, title, sub, c=GRN):
    cv.rr((cx - 150, cy - 230, cx + 150, cy + 230), 40, fill=C('0b1222'), out=LINE, w=5, a=a)
    cv.rr((cx - 40, cy - 214, cx + 40, cy - 202), 6, fill=LINE, a=a)
    cv.rr((cx - 125, cy - 60, cx + 125, cy + 110), 22, fill=mix(c, .18), out=c, w=3, a=a)
    cv.tx((cx, cy - 20), title, F(24, 'Black'), TXT, a)
    cv.tx((cx, cy + 20), sub, F(21, 'Bold'), c, a)
    cv.rr((cx - 90, cy + 50, cx + 90, cy + 92), 21, fill=c, a=a)
    cv.tx((cx, cy + 71), 'Open' if 'link' in title.lower() or '.' in sub else 'OK', F(22, 'Black'), BG, a)

MENU = ['import qrcode', '', 'while True:', '    print("1. Link or text")', '    print("2. Contact card")', '    print("3. Wi-Fi")', '    print("4. Exit")', '    choice = input("Choose: ")']
OPT1 = ['if choice == "1":', '    text = input("Link or text: ")', '    file = input("File name: ")', '    img = qrcode.make(text)', '    img.save(file + ".png")']
VC = ['BEGIN:VCARD', 'VERSION:3.0', 'FN:Ana Rivera', 'TEL:+1-555-0100', 'EMAIL:ana@example.com', 'END:VCARD']
BS = chr(92)
ESC = ['def esc(s):', '    for ch in ' + chr(39) + BS + BS + ';,:"' + chr(39) + ':', '        s = s.replace(ch, "' + BS + BS + '" + ch)', '    return s']
TT = [(0, 'PYTHON ', 'QR MAKER', CYAN), (ps(1), 'INSTALL', '', GRN), (ps(2), 'THE ', 'MENU', CYAN), (ps(3), '1 · ', 'LINK / TEXT', CYAN), (ps(4), '2 · ', 'CONTACT CARD', VIO),
      (ps(5), '3 · ', 'WI-FI', GRN), (ps(6), 'THE ', 'BUG', RED), (ps(7), 'SECURITY ', 'TIP', GOLD), (ps(8), 'YOUR ', 'TOOL', CYAN)]
def titles():
    return [(t0, [[(a, TXT if b else c), (b, c)]] if b else [[(a, c)]]) for t0, a, b, c in TT]

def mk(idx):
    def scene(cv, tl, ss):
        t = tl + SC[idx][0]
        if idx < 9:
            title(cv, t, titles())
            panel(cv, (60, 440, 1020, 1500))
        if idx == 0:
            for k, (nm, lab, w_, c) in enumerate([('link', 'Link', 'link.', CYAN), ('contact', 'Contact', 'card.', VIO), ('wifi', 'Wi-Fi', 'wi-fi.', GRN)]):
                qk = ap(t, wg(0, w_) - .3, .35)
                x = 220 + k * 320
                qr(cv, nm, x, 680, 230, qk, lab, c)
            q = ap(t, ps(0, 1) - .2, .3)
            editor(cv, (90, 920, 990, 1200), q, 'qr_maker.py', 'py', [('import qrcode', -99), ('img = qrcode.make("https://rankcore.ai")', -99), ('img.save("link.png")', -99)], t, None, 24)
            cv.chip(540, 1300, 'one script · three QR codes', CYAN, q, F(32, 'Black'), h=64)
            return
        if idx == 1:
            q = ap(t, ps(1), .3)
            term(cv, (90, 480, 990, 900), q, 'terminal')
            ti = wg(1, 'pip install qrcode,') - .1
            s_ = 'pip install "qrcode[pil]"'
            if t > ti:
                n = int(clamp((t - ti) / 1.0) * len(s_))
                cv.tx((120, 560), '$ ', FM(30), GRN, 1, 'lm'); codeline(cv, 120 + cv.tw('$ ', FM(30)), 560, s_, 1, 30, n)
            qo = ap(t, wg(1, 'extra') + .2, .3)
            cv.tx((120, 630), 'Successfully installed', FM(26), MUT, qo, 'lm')
            cv.tx((120, 680), 'pillow  pypng  qrcode', FM(26, True), GRN, qo, 'lm')
            qp = ap(t, wg(1, 'pillow,') - .3, .3)
            cv.rr((90, 960, 990, 1180), 26, fill=mix(GOLD, .14), out=GOLD, w=3, a=qp)
            cv.tx((540, 1030), '[pil] = Pillow', FM(44, True), GOLD, qp)
            cv.tx((540, 1110), 'the image library that saves your PNGs', F(30, 'Bold'), TXT, qp)
            return
        if idx == 2:
            ti = wg(2, 'import qrcode,') - .1; tw = wg(2, 'while') - .2
            tms = [wg(2, 'one'), wg(2, 'two'), wg(2, 'three'), wg(2, 'four')]
            L = [(MENU[0], ti), (MENU[1], ti), (MENU[2], tw), (MENU[3], tms[0] - .2), (MENU[4], tms[1] - .2), (MENU[5], tms[2] - .2), (MENU[6], tms[3] - .2), (MENU[7], tms[3] + .5)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 1000), 1, 'qr_maker.py', 'py', L, t, act, 24)
            qr_ = ap(t, tms[3] + 1, .3)
            term(cv, (90, 1040, 990, 1440), qr_, 'python qr_maker.py')
            for j, s_ in enumerate(['--- QR CODE MAKER ---', '1. Link or text', '2. Contact card', '3. Wi-Fi', '4. Exit', 'Choose: _']):
                cv.tx((120, 1110 + j * 52), s_, FM(26, j == 0), GRN if j == 0 else TXT, qr_, 'lm')
            return
        if idx == 3:
            L = [(OPT1[0], ps(3) - .1), (OPT1[1], wg(3, 'text') - .2), (OPT1[2], wg(3, 'file') - .2), (OPT1[3], wg(3, 'qrcode.make') - .2), (OPT1[4], wg(3, '.save') - .2)]
            act = max([i for i, (_, tc) in enumerate(L) if t >= tc] or [0])
            editor(cv, (90, 480, 990, 830), 1, 'qr_maker.py', 'py', L, t, act, 24)
            qq = ap(t, wg(3, 'png.') - .1, .35)
            qr(cv, 'link', 300, 1100, 280, qq, 'link.png', CYAN)
            qp = ap(t, wg(3, 'scan') - .2, .35)
            phone(cv, 770, 1110, qp, 'Open link?', 'rankcore.ai', CYAN)
            return
        if idx == 4:
            tl_ = [wg(4, 'begin:vcard') - .1, wg(4, 'version') - .1, wg(4, 'name') - .1, wg(4, 'phone') - .1, wg(4, 'email') - .1, wg(4, 'end:vcard') - .1]
            q = ap(t, ps(4), .3)
            cv.rr((90, 480, 990, 940), 20, fill=C('05080f'), out=VIO, w=3, a=q)
            cv.tx((120, 515), 'vCard text', F(22, 'Black'), VIO, q, 'lm')
            for j, (s_, tc) in enumerate(zip(VC, tl_)):
                a_ = ap(t, tc, .25)
                k_, v_ = s_.split(':', 1)
                y = 580 + j * 58
                cv.tx((130, y), k_ + ':', FM(30, True), VIO if j in (0, 5) else CYAN, a_, 'lm')
                cv.tx((130 + cv.tw(k_ + ':', FM(30, True)), y), v_, FM(30), TXT, a_, 'lm')
            qq = ap(t, wg(4, 'make') - .2, .35)
            qr(cv, 'contact', 300, 1170, 250, qq, 'contact.png', VIO)
            qp = ap(t, wg(4, 'scans') - .2, .35)
            phone(cv, 770, 1180, qp, 'Save contact?', 'Ana Rivera', VIO)
            return
        if idx == 5:
            parts = [('WIFI:', TXT, wg(5, 'wifi,')), ('T:WPA;', GOLD, wg(5, 'wpa.')), ('S:Cafe Guest;', CYAN, wg(5, 's')), ('P:latte2026;', PINK, wg(5, 'p')), (';', GRN, wg(5, 'semicolons.'))]
            q = ap(t, ps(5, 1), .3)
            cv.rr((90, 480, 990, 640), 20, fill=C('05080f'), out=GRN, w=3, a=q)
            f = FM(34, True); x = 540 - sum(cv.tw(p_[0], f) for p_ in parts) / 2
            for s_, c, tc in parts:
                cv.tx((x, 560), s_, f, c, ap(t, tc - .2, .25), 'lm'); x += cv.tw(s_, f)
            leg = [('T', 'security type', GOLD, wg(5, 't')), ('S', 'network name', CYAN, wg(5, 's')), ('P', 'password', PINK, wg(5, 'p')), (';;', 'end', GRN, wg(5, 'semicolons.'))]
            for k, (a_, b_, c, tc) in enumerate(leg):
                qk = ap(t, tc - .2, .25)
                x = 110 + (k % 2) * 450; y = 690 + (k // 2) * 80
                cv.rr((x, y, x + 420, y + 64), 16, fill=mix(c, .14), out=c, w=2, a=qk)
                cv.tx((x + 30, y + 32), a_, FM(28, True), c, qk, 'lm'); cv.tx((x + 100, y + 32), b_, F(26, 'Bold'), TXT, qk, 'lm')
            qq = ap(t, wg(5, 'scan') - .3, .35)
            qr(cv, 'wifi', 300, 1170, 250, qq, 'wifi.png', GRN)
            qp = ap(t, wg(5, 'join') - .2, .35)
            phone(cv, 770, 1180, qp, 'Join network?', 'Cafe Guest', GRN)
            return
        if idx == 6:
            q = ap(t, ps(6, 1) - .2, .3)
            cv.tx((110, 510), 'password:  latte;2026', FM(32, True), TXT, q, 'lm')
            bad = ap(t, wg(6, 'breaks.') - .2, .3)
            cv.rr((90, 560, 990, 680), 18, fill=mix(RED, .14), out=RED, w=3, a=q)
            f = FM(28, True); x = 120
            for s_, c in [('WIFI:T:WPA;S:Cafe Guest;P:latte', TXT), (';', RED), ('2026;;', MUT)]:
                cv.tx((x, 620), s_, f, c, q, 'lm'); x += cv.tw(s_, f)
            if bad > 0:
                xmark(cv, 945, 620, RED, bad, 18)
                cv.tx((540, 720), 'scanner thinks the password ends here', F(26, 'Bold'), RED, bad)
            te = wg(6, 'helper') - .3
            L = [(ESC[i], te + i * .25) for i in range(4)]
            editor(cv, (90, 780, 990, 1100), ap(t, wg(6, 'backslash', 1) - .4, .3), 'qr_maker.py', 'py', L, t, None, 25)
            qg = ap(t, te + 1.4, .3)
            cv.rr((90, 1150, 990, 1270), 18, fill=mix(GRN, .14), out=GRN, w=3, a=qg)
            x = 120
            for s_, c in [('WIFI:T:WPA;S:Cafe Guest;P:latte', TXT), (BS + ';', GRN), ('2026;;', TXT)]:
                cv.tx((x, 1210), s_, f, c, qg, 'lm'); x += cv.tw(s_, f)
            if qg > .5: check(cv, 945, 1210, GRN, qg)
            cv.tx((540, 1340), 'escape  \\  ;  ,  :  "  with a backslash', FM(28, True), GOLD, ap(t, te + 1.8, .3))
            return
        if idx == 7:
            q = ap(t, wg(7, 'plain') - .5, .3)
            qr(cv, 'wifi2', 300, 720, 260, ap(t, ps(7), .3), None, GOLD)
            cv.rr((520, 560, 990, 880), 24, fill=C('05080f'), out=GOLD, w=3, a=q)
            cv.tx((550, 610), 'what is inside:', F(24, 'Bold'), MUT, q, 'lm')
            cv.tx((550, 680), 'S:Cafe Guest', FM(28, True), CYAN, q, 'lm')
            cv.tx((550, 740), 'P:latte' + BS + ';2026', FM(28, True), RED, q, 'lm')
            cv.tx((550, 820), 'plain text', F(30, 'Black'), RED, q, 'lm')
            qa = ap(t, wg(7, 'photo,') - .3, .3)
            cv.rr((90, 960, 990, 1080), 22, fill=mix(RED, .12), out=RED, w=3, a=qa)
            cv.tx((540, 1020), 'anyone who scans or photographs it has it', F(30, 'Black'), TXT, qa)
            qg = ap(t, wg(7, 'guest') - .3, .3)
            for k, (s_, ok) in enumerate([('guest network', True), ('main network', False)]):
                x = 110 + k * 450; c = GRN if ok else RED
                cv.rr((x, 1140, x + 410, 1280), 24, fill=mix(c, .14), out=c, w=3, a=qg)
                cv.tx((x + 180, 1210), s_, F(34, 'Black'), TXT, qg)
                (check if ok else (lambda cv_, x_, y_, c_, a_: xmark(cv_, x_, y_, c_, a_, 16)))(cv, x + 370, 1210, c, qg)
            return
        if idx == 8:
            for k, (nm, c) in enumerate([('link', CYAN), ('contact', VIO), ('wifi', GRN)]):
                qr(cv, nm, 220 + k * 320, 680, 220, ap(t, ps(8) + k * .25, .3), ['Link', 'Contact', 'Wi-Fi'][k], c)
            qf = ap(t, wg(8, 'fifty') - .2, .3)
            cv.tx((540, 1000), '~50 lines of Python', F(56, 'Black'), TXT, qf)
            cv.chip(540, 1120, 'qrcode · vCard · WIFI: format · escaping', CYAN, qf, F(28, 'Black'), h=60)
            cv.rr((280, 1220, 800, 1330), 55, fill=GOLD, a=ap(t, wg(8, 'save') - .2, .3))
            cv.tx((540, 1275), 'Save + build it tonight', F(36, 'Black'), BG, ap(t, wg(8, 'save') - .2, .3))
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
