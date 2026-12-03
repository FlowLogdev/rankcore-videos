# ---------- SSH hardening ----------
CHIP = 'LINUX · SECURITY'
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


PR = '$ '; LP = 'laptop$ '
def CU(p, w, n=0, d=-.2): return ('w', p, w, n, d)
# step info: p -> (chip, title, color)
STEP = {1: ('STEP 1 / 8', 'Add your SSH key first', CYAN), 2: ('STEP 2 / 8', 'Back up the config', CYAN), 3: ('STEP 3 / 8', 'Create a drop-in file', CYAN),
        4: ('MISTAKE #1', 'Drop-in file order', RED), 5: ('STEP 4 / 8', 'Check the syntax', CYAN), 6: ('STEP 5 / 8', "Confirm what's active", CYAN),
        7: ('STEP 6 / 8', 'Open the new port', CYAN), 8: ('STEP 7 · MISTAKE #2', 'Apply it the right way', RED), 9: ('STEP 8 / 8', 'Test, then close port 22', GRN)}
# lines: (kind, text, cue)  kind: cmd/out/ok/bad/file/blank
TERML = {
 1: [('cmdl', 'ssh-copy-id admin@server', CU(1, 'ssh-copy-id')), ('out', 'Number of key(s) added: 1', CU(1, 'laptop')), ('ok', 'key login works', CU(1, 'keep'))],
 2: [('cmd', 'sudo cp /etc/ssh/sshd_config \\', CU(2, 'copy')), ('cmd2', '     /etc/ssh/sshd_config.bak', CU(2, '.bak'))],
 3: [('cmd', 'sudo nano /etc/ssh/sshd_config.d/\\', CU(3, 'sshd_config.d')), ('cmd2', '     00-hardening.conf', CU(3, 'folder')), ('blank', '', CU(3, 'folder')),
     ('file', 'Port 2222', CU(3, '2222.')), ('file', 'PermitRootLogin no', CU(3, 'permitrootlogin,')), ('file', 'PasswordAuthentication no', CU(3, 'passwordauthentication,')),
     ('file', 'PubkeyAuthentication yes', CU(3, 'passwordauthentication,', 0, .8)), ('file', 'MaxAuthTries 3', CU(3, 'maxauthtries,')), ('file', 'AllowUsers admin', CU(3, 'allowusers,'))],
 4: [('cmd', 'ls /etc/ssh/sshd_config.d/', CU(4, 'already')), ('out', '50-cloud-init.conf', CU(4, 'cloud-init')), ('cmd', 'cat .../50-cloud-init.conf', CU(4, 'called')),
     ('bad', 'PasswordAuthentication yes', CU(4, 'turns'))],
 5: [('cmd', 'sudo sshd -t', CU(5, 'sshd -t')), ('blank', '', CU(5, 'no')), ('ok', 'no output = no errors', CU(5, 'no'))],
 6: [('cmd', "sudo sshd -T | grep -Ei \\", CU(6, 'sshd -t')), ('cmd2', "     'port |permitroot|passwordauth'", CU(6, 'grep')), ('out', 'port 2222', CU(6, 'password')),
     ('out', 'permitrootlogin no', CU(6, 'root')), ('out', 'passwordauthentication no', CU(6, 'root', 0, .4))],
 7: [('cmd', 'sudo ufw limit 2222/tcp', CU(7, 'ufw limit 2222')), ('out', 'Rule added', CU(7, 'limit', 1)), ('out', 'Rule added (v6)', CU(7, 'limit', 1, .2))],
 8: [('cmd', 'sudo systemctl restart ssh', CU(8, 'restarting')), ('bad', 'still listening on :22', CU(8, 'change')),
     ('cmd', 'sudo systemctl daemon-reload', CU(8, 'systemctl daemon-reload,')), ('cmd', 'sudo systemctl restart ssh.socket', CU(8, 'ssh.socket.')), ('ok', 'now listening on :2222', CU(8, 'ssh.socket.', 0, 1.0))],
 9: [('cmdl', 'ssh -p 2222 admin@server', CU(9, 'second')), ('out', 'Welcome to Ubuntu 24.04 LTS', CU(9, 'port')),
     ('cmd', 'sudo ss -tlnp | grep 2222', CU(9, 'ss,')), ('out', 'LISTEN 0 4096 0.0.0.0:2222', CU(9, 'ss,', 0, .5)),
     ('cmd', 'sudo ufw delete allow 22/tcp', CU(9, '22')), ('out', 'Rule deleted', CU(9, 'firewall')), ('cmd', 'exit   # old session', CU(9, 'old'))]}
CALL = {1: ('Keep this session open: it is your lifeline', GOLD, CU(1, 'lifeline', 0, -.8)),
        2: ('Something breaks? Copy the .bak back', GRN, CU(2, 'roll')),
        3: ('Password login OFF only after your key works', GOLD, CU(3, 'allowusers,', 0, 1.2)),
        5: ('Typo here = locked out. Always test first', GOLD, CU(5, 'errors.', 0, .4)),
        6: ('Trust sshd -T, not the file', GRN, CU(6, 'trust')),
        7: ('limit = blocks IPs hammering the port', CYAN, CU(7, 'brute')),
        9: ('Close the old session LAST', GOLD, CU(9, 'old', 0, -.5))}
def cue(c):
    _, p, w, n, d = c
    return wg(p, w, n) + d
def titles():
    T = [(0, [[('SSH ', CYAN), ('HARDENING', TXT)]])]
    for p in range(1, 10):
        T.append((ps(p), [[('SSH ', CYAN), ('HARDENING', TXT)]]))
    return [(ps(10) - 99, T[0][1])]

def mk(idx):
    def scene(cv, tl, ss):
        t = tl + SC[idx][0]
        if idx < 10:
            title(cv, t, [(0, [[('SSH ', CYAN), ('HARDENING', TXT)]])])
            panel(cv, (60, 440, 1020, 1500))
        if idx == 0:
            q = ap(t, .2, .4)
            lock(cv, 540, 640, CYAN, q, 2.2)
            cv.tx((540, 820), 'Ubuntu · OpenSSH', F(40, 'Black'), TXT, q)
            cv.chip(540, 900, '8 steps', CYAN, ap(t, wg(0, 'eight') - .2, .3), F(36, 'Black'), h=70)
            qm = ap(t, wg(0, 'mistakes') - .3, .3)
            cv.rr((110, 1000, 970, 1200), 26, fill=mix(RED, .14), out=RED, w=4, a=qm)
            cv.tx((540, 1065), '+ 2 mistakes most tutorials make', F(38, 'Black'), TXT, qm)
            cv.tx((540, 1140), 'that leave your server wide open', F(32, 'Bold'), RED, ap(t, wg(0, 'open') - .3, .3))
            cv.tx((540, 1300), 'Ubuntu 22.04 / 24.04 · Debian', F(26, 'Bold'), MUT, q)
            return
        if 1 <= idx <= 9:
            chip_, ttl, c = STEP[idx]
            qh = ap(t, ps(idx), .3)
            cv.rr((90, 465, 990, 590), 22, fill=mix(c, .14), out=c, w=3, a=qh)
            cv.chip(90 + 30 + cv.tw(chip_, F(22, 'Black')) / 2 + 20, 500, chip_, c, qh, F(22, 'Black'), h=40)
            cv.tx((120, 555), ttl, F(38, 'Black'), TXT, qh, 'lm')
            term(cv, (90, 610, 990, 1310), ap(t, ps(idx) + .1, .3), 'admin@server: ~')
            y = 690
            for kind, txt, cu in TERML[idx]:
                tc = cue(cu)
                if t < tc: break
                f = FM(25)
                if kind in ('cmd', 'cmdl'):
                    pr = LP if kind == 'cmdl' else PR
                    n = int(clamp((t - tc) / max(.5, len(txt) * .03)) * len(txt))
                    cv.tx((120, y), pr, f, GRN if kind == 'cmd' else GOLD, 1, 'lm')
                    cv.tx((120 + cv.tw(pr, f), y), txt[:n] + ('_' if n < len(txt) and int(t * 4) % 2 else ''), f, TXT, 1, 'lm')
                elif kind == 'cmd2':
                    n = int(clamp((t - tc) / max(.5, len(txt) * .03)) * len(txt))
                    cv.tx((120, y), txt[:n], f, TXT, 1, 'lm')
                elif kind == 'out': cv.tx((120, y), txt, f, MUT, ap(t, tc, .2), 'lm')
                elif kind == 'file': cv.tx((150, y), txt, f, CYAN, ap(t, tc, .2), 'lm'); cv.rr((120, y - 16, 128, y + 16), 3, fill=CYAN, a=ap(t, tc, .2))
                elif kind == 'ok':
                    a_ = ap(t, tc, .25); check(cv, 140, y, GRN, a_); cv.tx((175, y), txt, F(28, 'Black'), GRN, a_, 'lm')
                elif kind == 'bad':
                    a_ = ap(t, tc, .25); xmark(cv, 140, y, RED, a_, 13); cv.tx((175, y), txt, FM(25), RED, a_, 'lm')
                y += 50
            if idx == 4:
                qo = ap(t, wg(4, 'first') - .5, .3)
                cv.tx((120, y + 20), 'sshd reads files in order. First value wins:', F(26, 'Bold'), TXT, qo, 'lm')
                for k, (nm, ok, w_) in enumerate([('00-hardening', True, '00,'), ('50-cloud-init', None, 'cloud-init'), ('99-hardening', False, '99.')]):
                    qk = ap(t, wg(4, w_) - .1, .3) if k != 0 else ap(t, wg(4, '00,') - .2, .3)
                    x = 120 + k * 290; yy = y + 70
                    col = GRN if ok else (RED if ok is False else GOLD)
                    cv.rr((x, yy, x + 270, yy + 90), 16, fill=mix(col, .16), out=col, w=3, a=qk)
                    cv.tx((x + 135, yy + 32), f'{k + 1}. read ' + ('first' if k == 0 else 'next' if k == 1 else 'last'), F(20, 'Bold'), MUT, qk)
                    cv.tx((x + 135, yy + 64), nm, FM(22, True), TXT, qk)
            if idx == 8:
                qm = ap(t, wg(8, 'socket') - .3, .3)
                cv.tx((120, 1265), 'Ubuntu 22.10+ / 24.04: SSH is socket-activated', F(26, 'Bold'), GOLD, qm, 'lm')
            if idx in CALL:
                s_, cc, cu = CALL[idx]
                qc = ap(t, cue(cu), .3)
                cv.rr((90, 1340, 990, 1460), 24, fill=mix(cc, .16), out=cc, w=3, a=qc)
                cv.tx((540, 1400), s_, F(32, 'Black'), TXT, qc)
            elif idx in (4, 8):
                qc = ap(t, wg(idx, 'first' if idx == 4 else 'ssh.socket.') - .2 + (.6 if idx == 8 else 0), .3)
                cv.rr((90, 1340, 990, 1460), 24, fill=mix(GRN, .16), out=GRN, w=3, a=qc)
                cv.tx((540, 1400), 'name yours 00-hardening.conf' if idx == 4 else 'daemon-reload + restart ssh.socket', F(32, 'Black'), TXT, qc)
            return
        q = ap(tl, .1, .6)
        paste_logo(cv, _LF, 540 - _LF.width / 2, 300 + 20 * (1 - q), q)
        cv.tx((540, 900), 'LEARN AI · CODE · CLOUD · DEVOPS', F(32, 'ExtraBold'), TXT, q)
        qf = ap(tl, .2, .4)
        pul = 1 + .025 * math.sin(tl * 5)
        cv.rr((540 - 400 * pul, 980, 540 + 400 * pul, 1220), 40, fill=mix(GOLD, .12), out=GOLD, w=4, a=qf)
        cv.tx((540, 1050), 'FOLLOW US', F(64, 'Black'), TXT, qf)
        cv.tx((540, 1135), 'for more learning', F(40, 'ExtraBold'), CYAN, qf)
        cv.tx((540, 1185), 'EVERY SINGLE DAY', F(34, 'Black'), ORG, ap(t, wg(10, 'single') - .1, .3))
        cv.rr((540 - 230, 1270, 540 + 230, 1360), 45, fill=CYAN, a=ap(tl, .8, .3))
        cv.tx((540, 1316), '@rankcore.ai', F(44, 'ExtraBold'), BG, ap(tl, .8, .3))
    return scene

SCENES = [mk(i) for i in range(11)]
