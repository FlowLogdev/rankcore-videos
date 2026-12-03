# ---------- Linux crash course pt2 ----------
CHIP = 'LINUX · PART 2'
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

def laptop(cv, cx, cy, c, a=1., s=1.):
    cv.rr((cx - 46 * s, cy - 32 * s, cx + 46 * s, cy + 22 * s), 6, fill=SURF2, out=c, w=3, a=a)
    cv.rr((cx - 60 * s, cy + 22 * s, cx + 60 * s, cy + 32 * s), 4, fill=c, a=a)
def cube(cv, cx, cy, c, a=1., s=1.):
    p = [(cx, cy - 40 * s), (cx + 36 * s, cy - 20 * s), (cx + 36 * s, cy + 20 * s), (cx, cy + 40 * s), (cx - 36 * s, cy + 20 * s), (cx - 36 * s, cy - 20 * s)]
    cv.d.polygon(p, fill=mix(c, .2 * a), outline=mix(c, a), width=3)
    cv.ln([(cx - 36 * s, cy - 20 * s), (cx, cy), (cx + 36 * s, cy - 20 * s)], c, 3, a); cv.ln([(cx, cy), (cx, cy + 40 * s)], c, 3, a)
def server(cv, cx, cy, c, a=1., s=1.):
    for k in range(3):
        y = cy - 60 * s + k * 42 * s
        cv.rr((cx - 80 * s, y, cx + 80 * s, y + 36 * s), 8, fill=SURF2, out=c, w=3, a=a)
        cv.el((cx + 50 * s, y + 12 * s, cx + 62 * s, y + 24 * s), fill=GRN, a=a)
        cv.ln([(cx - 60 * s, y + 18 * s), (cx + 20 * s, y + 18 * s)], LINE, 4, a)


def keycap(cv, cx, cy, label, a=1., w=None, hot=0.):
    f = F(34, 'Black'); w = w or max(90, cv.tw(label, f) + 50)
    cv.rr((cx - w / 2, cy - 38 + 6, cx + w / 2, cy + 38 + 6), 14, fill=C('0a0f1c'), a=a)
    cv.rr((cx - w / 2, cy - 38 - 4 * hot, cx + w / 2, cy + 38 - 4 * hot), 14, fill=mix(GRN, .25 + .5 * hot) if hot else SURF2, out=GRN if hot else LINE, w=3, a=a)
    cv.tx((cx, cy - 4 * hot), label, f, BG if hot > .6 else TXT, a)
    return w
def chord(cv, t, keys, t0, y=530):
    # keys: list of (label, time) ; draws "Ctrl + B  then  X"
    f = F(34, 'Black'); parts = []
    for i, (lab, tk) in enumerate(keys):
        parts.append(('k', lab, tk))
        if i == 0: parts.append(('t', '+', tk))
        elif i == 1 and len(keys) > 2: parts.append(('t', 'then', keys[2][1]))
    widths = [max(90, cv.tw(p[1], f) + 50) if p[0] == 'k' else cv.tw(p[1], F(30, 'Bold')) + 30 for p in parts]
    x = 540 - sum(widths) / 2
    for p, w in zip(parts, widths):
        a = ap(t, p[2] - .2, .25)
        if p[0] == 'k':
            hot = clamp(1 - abs(t - p[2] - .3) / .6) if t > p[2] else 0
            keycap(cv, x + w / 2, y, p[1], a, w, hot)
        else: cv.tx((x + w / 2, y), p[1], F(30, 'Bold'), MUT, a)
        x += w
def tbox(cv, box, a, name, status=None, sa=1.):
    term(cv, box, a, name)
    if status:
        x0, y0, x1, y1 = box
        cv.rr((x0 + 2, y1 - 48, x1 - 2, y1 - 2), 0, fill=C('16a34a'), a=a * sa)
        cv.tx((x0 + 20, y1 - 25), status, FM(24, True), C('04140a'), a * sa, 'lm')
        cv.tx((x1 - 20, y1 - 25), 'srv01  19:25', FM(22, True), C('04140a'), a * sa, 'rm')
def lines(cv, t, L, x=120, y=690, dy=48, size=25):
    for kind, txt, tc in L:
        if t < tc: break
        f = FM(size)
        if kind == 'cmd':
            n = int(clamp((t - tc) / max(.5, len(txt) * .03)) * len(txt))
            cv.tx((x, y), '$ ', f, GRN, 1, 'lm'); cv.tx((x + cv.tw('$ ', f), y), txt[:n], f, TXT, 1, 'lm')
        elif kind == 'out': cv.tx((x, y), txt, f, MUT, ap(t, tc, .2), 'lm')
        elif kind == 'hi': cv.tx((x, y), txt, f, GOLD, ap(t, tc, .2), 'lm')
        elif kind == 'ok': cv.tx((x, y), txt, f, GRN, ap(t, tc, .2), 'lm')
        elif kind == 'com': cv.tx((x, y), txt, f, C('64748b'), ap(t, tc, .2), 'lm')
        y += dy
    return y
def callout(cv, t, tc, s_, c):
    q = ap(t, tc, .3)
    cv.rr((90, 1340, 990, 1460), 24, fill=mix(c, .16), out=c, w=3, a=q)
    cv.tx((540, 1400), s_, F(32, 'Black'), TXT, q)


CMDS = [('ping', 'test connectivity'), ('ip a', 'interfaces + IPs'), ('dig', 'DNS lookup'), ('wget', 'download files'), ('apt', 'manage packages'),
        ('dpkg -l', 'list packages'), ('sudo', 'run as root'), ('uname -a', 'kernel info'), ('free -h', 'memory usage'), ('crontab -e', 'schedule jobs')]
COL = [CYAN, BLUE, VIO, GRN, GOLD, ORG, RED, PINK, CYAN, GOLD]
def sidebar(cv, t, cur, intro=False, alldone=False):
    for i, (c_, sub) in enumerate(CMDS):
        y = 470 + i * 101
        a = ap(t, .3 + i * .12, .25) if intro else 1
        on = (i == cur); done = alldone or (cur is not None and i < cur)
        c = COL[i]
        cv.rr((80, y, 400 + (14 if on else 0), y + 88), 16, fill=mix(c, .55) if on else (mix(c, .12) if done else SURF2), out=c if (on or done) else LINE, w=3 if on else 2, a=a)
        cv.el((96, y + 26, 132, y + 62), fill=GRN if done else (BG if on else mix(c, .3)), a=a)
        cv.tx((114, y + 44), str(i + 1), F(18, 'Black'), BG if done else TXT, a)
        cv.tx((150, y + 32), c_, FM(26, True), BG if on else TXT, a, 'lm')
        cv.tx((150, y + 64), sub, F(18, 'Bold'), BG if on else MUT, a, 'lm')
def tip(cv, t, tc, s1, s2, c=GOLD, y=1110):
    q = ap(t, tc, .3)
    cv.rr((430, y, 1000, y + 190), 22, fill=mix(c, .16), out=c, w=3, a=q)
    cv.tx((455, y + 52), s1, F(26, 'Black'), c, q, 'lm')
    cv.runs = None
    words = s2.split(); line = ''; yy = y + 100
    for w in words:
        if cv.tw(line + ' ' + w, F(24, 'Bold')) > 520:
            cv.tx((455, yy), line.strip(), F(24, 'Bold'), TXT, q, 'lm'); line = ''; yy += 36
        line += ' ' + w
    cv.tx((455, yy), line.strip(), F(24, 'Bold'), TXT, q, 'lm')
def tl(cv, t, L, y=550, size=20, dy=36):
    x = 455
    for kind, txt, tc in L:
        if t < tc: break
        f = FM(size)
        if kind == 'cmd':
            n = int(clamp((t - tc) / max(.4, len(txt) * .03)) * len(txt))
            cv.tx((x, y), '$ ', f, GRN, 1, 'lm'); cv.tx((x + cv.tw('$ ', f), y), txt[:n], f, TXT, 1, 'lm')
        else:
            col = {'out': MUT, 'hi': GOLD, 'ok': GRN, 'bad': RED, 'com': C('64748b')}[kind]
            cv.tx((x, y), txt, f, col, ap(t, tc, .2), 'lm')
        y += dy
    return y
TT = [(0, 'LINUX COMMANDS ', 'PART 2', CYAN), (ps(11), 'LINUX COMMANDS ', 'PART 2', CYAN)]
def titles():
    return [(0, [[('LINUX CRASH COURSE · ', TXT), ('PART 2', CYAN)]])]

def mk(idx):
    def scene(cv, tl_, ss):
        t = tl_ + SC[idx][0]
        if idx < 12:
            title(cv, t, titles())
            panel(cv, (60, 440, 1020, 1500))
        if idx == 0:
            sidebar(cv, t, None, intro=True)
            q = ap(t, .2, .4)
            cv.rr((430, 470, 1000, 900), 26, fill=mix(CYAN, .12), out=CYAN, w=3, a=q)
            cv.tx((715, 560), 'PART 2', F(80, 'Black'), CYAN, q)
            cv.tx((715, 660), '10 commands', F(44, 'Black'), TXT, q)
            cv.tx((715, 720), 'you use every week', F(30, 'Bold'), MUT, q)
            cv.tx((715, 820), 'for developers', F(28, 'Bold'), GOLD, q)
            qd = ap(t, wg(0, 'trips') - .3, .3)
            cv.rr((430, 940, 1000, 1170), 26, fill=mix(RED, .14), out=RED, w=3, a=qd)
            cv.tx((715, 1010), '+ the detail', F(40, 'Black'), TXT, qd)
            cv.tx((715, 1080), 'that trips people up', F(34, 'Black'), RED, qd)
            return
        if 1 <= idx <= 10:
            i = idx - 1
            sidebar(cv, t, i)
            term(cv, (430, 470, 1000, 1080), 1, 'dev@srv01: ~')
            c0 = ps(idx, 1) - .2
            if idx == 1:
                L = [('cmd', 'ping -c 4 example.com', c0), ('out', 'PING example.com 56 bytes', c0 + 1.0)] + [('out', f'64 bytes: icmp_seq={k} time={12 + k * .3:.1f} ms', c0 + 1.3 + k * .35) for k in range(1, 5)] + [('ok', '4 sent, 4 received, 0% loss', c0 + 3.0)]
                tl(cv, t, L)
                tip(cv, t, wg(1, 'forever') - .3, 'Linux pings forever', 'add -c 4 to send 4 packets and stop (Ctrl+C also stops it)')
            elif idx == 2:
                L = [('cmd', 'ip a', c0), ('out', '1: lo: LOOPBACK,UP', c0 + .7), ('out', '   inet 127.0.0.1/8', c0 + .9), ('out', '2: eth0: BROADCAST,UP', c0 + 1.1), ('hi', '   inet 10.0.0.15/24', c0 + 1.3), ('com', '# ifconfig: command not found', wg(2, 'ifconfig,'))]
                tl(cv, t, L)
                tip(cv, t, wg(2, 'replaced') - .3, 'ifconfig is legacy', 'ip a replaced it. Many new servers do not even ship ifconfig')
            elif idx == 3:
                L = [('cmd', 'dig example.com', c0), ('out', ';; ANSWER SECTION:', c0 + .9), ('out', 'example.com. 300 IN A ...', c0 + 1.1), ('cmd', 'dig +short example.com', wg(3, '+short,') - .2), ('hi', '203.0.113.10   # example IP', wg(3, '+short,') + 1.0)]
                tl(cv, t, L)
                tip(cv, t, wg(3, 'website') - .3, 'Site down, server fine?', 'check DNS first. Wrong DNS = nobody finds your server', RED)
            elif idx == 4:
                tc_ = wg(4, '-c,') - .2
                L = [('cmd', 'wget https://example.com/tool.tar.gz', c0), ('out', 'Saving to: tool.tar.gz', c0 + 1.4), ('bad', '43% ... connection reset', c0 + 2.2), ('cmd', 'wget -c https://example.com/tool.tar.gz', tc_), ('ok', '100% resumed and saved', tc_ + 1.8)]
                tl(cv, t, L, size=18)
                tip(cv, t, tc_, '-c = continue', 'resumes a broken download instead of starting over', GRN)
            elif idx == 5:
                tu = wg(5, 'apt update') - .2; tg = wg(5, 'apt upgrade') - .2
                L = [('cmd', 'sudo apt update', tu), ('out', 'Reading package lists... Done', tu + .9), ('hi', '12 packages can be upgraded', tu + 1.3), ('cmd', 'sudo apt upgrade', tg), ('ok', '12 upgraded, 0 newly installed', tg + 1.2)]
                tl(cv, t, L)
                tip(cv, t, wg(5, 'mix-up.') - .3, 'update ≠ upgrade', 'update refreshes the list. upgrade installs. Run update first', GOLD)
            elif idx == 6:
                tg = wg(6, 'grep') - .2; tr = wg(6, 'rpm -qa') - .2
                L = [('cmd', 'dpkg -l | wc -l', c0), ('out', '612', c0 + .8), ('cmd', 'dpkg -l | grep nginx', tg), ('hi', 'ii  nginx  1.24.0  amd64', tg + 1.0), ('com', '# Red Hat / Rocky / Fedora:', tr - .2), ('cmd', 'rpm -qa | grep nginx', tr)]
                tl(cv, t, L)
                tip(cv, t, tr, 'Debian / Ubuntu only', 'on Red Hat systems use rpm -qa', ORG)
            elif idx == 7:
                tb = wg(7, 'sudo !!') - .2
                L = [('cmd', 'sudo whoami', c0), ('hi', 'root', c0 + .7), ('cmd', 'apt upgrade', tb - 1.4), ('bad', 'E: Permission denied', tb - .6), ('cmd', 'sudo !!', tb), ('ok', 'sudo apt upgrade  ...ok', tb + .9)]
                tl(cv, t, L)
                tip(cv, t, tb, 'sudo !! = "again, as root"', 'reruns your last command with sudo when you forgot it', RED)
            elif idx == 8:
                tr = wg(8, '-r') - .2
                L = [('cmd', 'uname -a', c0), ('out', 'Linux srv01 6.8.0-49-generic', c0 + .9), ('out', '  SMP x86_64 GNU/Linux', c0 + 1.1), ('cmd', 'uname -r', tr), ('hi', '6.8.0-49-generic', tr + .7)]
                tl(cv, t, L)
                tip(cv, t, tr, '-r = kernel version only', 'perfect for bug reports and checking updates', PINK)
            elif idx == 9:
                L = [('cmd', 'free -h', c0), ('out', '        total  used  free  cache  avail', c0 + .8), ('out', 'Mem:    7.7G   1.9G  312M  5.5G   5.6G', c0 + 1.0), ('out', 'Swap:   2.0G   0B    2.0G', c0 + 1.2)]
                tl(cv, t, L, size=19)
                tf = wg(9, 'tiny.') - .4; ta = wg(9, 'available') - .3
                if t > tf: cw = cv.tw('x', FM(19)); cv.rr((455 + 21.4 * cw, 568, 455 + 26.4 * cw, 640), 6, out=RED, w=3, a=ap(t, tf, .2))
                if t > ta: cw = cv.tw('x', FM(19)); cv.rr((455 + 34.4 * cw, 568, 455 + 39.8 * cw, 640), 6, out=GRN, w=3, a=ap(t, ta, .2))
                tip(cv, t, ta, 'Look at "available"', 'Linux uses spare RAM as cache on purpose. Low "free" is normal', GRN)
            elif idx == 10:
                L = [('cmd', 'crontab -e', c0), ('com', '# m h dom mon dow  command', c0 + 1.0), ('hi', '0 2 * * * /usr/local/bin/backup.sh', c0 + 1.4)]
                tl(cv, t, L, size=19)
                tk = wg(10, '-r') - .3
                qk = ap(t, tk, .3)
                for j, (k_, hot) in enumerate([('E', 0), ('R', 1)]):
                    x = 600 + j * 110
                    cv.rr((x - 46, 820, x + 46, 912), 14, fill=mix(RED, .5) if hot else SURF2, out=RED if hot else LINE, w=3, a=qk)
                    cv.tx((x, 866), k_, F(40, 'Black'), TXT, qk)
                cv.tx((870, 866), 'neighbors!', F(26, 'Black'), RED, qk)
                td = wg(10, 'crontab -r') - .2
                if t > td:
                    tl(cv, t, [('cmd', 'crontab -r', td), ('bad', 'all jobs deleted. no warning.', td + .8)], y=960, size=19)
                tip(cv, t, wg(10, 'full') - .3, 'Cron has a tiny PATH', 'always use full paths like /usr/local/bin/backup.sh. Back up with crontab -l', GOLD)
            return
        if idx == 11:
            sidebar(cv, t, None, alldone=True)
            q = ap(t, ps(11), .3)
            cv.rr((430, 470, 1000, 900), 26, fill=mix(GRN, .12), out=GRN, w=3, a=q)
            cv.tx((715, 600), 'PART 2', F(80, 'Black'), GRN, q)
            cv.tx((715, 700), 'complete', F(44, 'Black'), TXT, q)
            qs = ap(t, wg(11, 'save') - .3, .3)
            cv.rr((450, 960, 980, 1070), 55, fill=GOLD, a=qs)
            cv.tx((715, 1015), 'Save this', F(44, 'Black'), BG, qs)
            cv.tx((715, 1160), 'Part 1: outage map', F(26, 'Bold'), MUT, qs)
            return
        q = ap(tl_, .1, .6)
        paste_logo(cv, _LF, 540 - _LF.width / 2, 300 + 20 * (1 - q), q)
        cv.tx((540, 900), 'LEARN AI · CODE · CLOUD · DEVOPS', F(32, 'ExtraBold'), TXT, q)
        qf = ap(tl_, .2, .4)
        pul = 1 + .025 * math.sin(tl_ * 5)
        cv.rr((540 - 400 * pul, 980, 540 + 400 * pul, 1220), 40, fill=mix(GOLD, .12), out=GOLD, w=4, a=qf)
        cv.tx((540, 1050), 'FOLLOW US', F(64, 'Black'), TXT, qf)
        cv.tx((540, 1135), 'for more learning', F(40, 'ExtraBold'), CYAN, qf)
        cv.tx((540, 1185), 'EVERY SINGLE DAY', F(34, 'Black'), ORG, ap(t, wg(12, 'single') - .1, .3))
        cv.rr((540 - 230, 1270, 540 + 230, 1360), 45, fill=CYAN, a=ap(tl_, .8, .3))
        cv.tx((540, 1316), '@rankcore.ai', F(44, 'ExtraBold'), BG, ap(tl_, .8, .3))
    return scene

SCENES = [mk(i) for i in range(13)]
