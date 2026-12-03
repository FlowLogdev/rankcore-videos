
# ---------- chrome ----------
def header(cv):
    paste_logo(cv, _LE, 48, 52)
    f = F(36, 'Black'); w1 = cv.tw('RANKCORE', f); x0 = 48 + _LE.width + 18
    cv.tx((x0, 110), 'RANKCORE', f, TXT, 1, 'lm'); cv.tx((x0 + w1, 110), '.AI', f, CYAN, 1, 'lm')
    cv.chip(W - 70 - (cv.tw(CHIP, F(22, 'Bold')) + 40) / 2, 110, CHIP, MUT, 1, F(22, 'Bold'), pad=20, h=48, fill=SURF)

def captions(cv, t):
    ch = None
    for i, c in enumerate(CHUNKS):
        nxt = CHUNKS[i + 1][0]['t0'] if i + 1 < len(CHUNKS) else c[-1]['t1'] + .6
        end = min(nxt, c[-1]['t1'] + .6)
        if c[0]['t0'] - .05 <= t < end: ch = c; break
    if not ch: return
    f = F(56, 'ExtraBold'); sp = cv.tw(' ', f)
    ws = [x['w'] for x in ch]
    tot = sum(cv.tw(w, f) for w in ws) + sp * (len(ws) - 1)
    y = 1640
    cv.rr((540 - tot / 2 - 36, y - 56, 540 + tot / 2 + 36, y + 56), 28, fill=C('101828'), out=LINE, w=2)
    x = 540 - tot / 2
    for x_ in ch:
        on = x_['t0'] - .03 <= t
        cv.tx((x, y + 2), x_['w'], f, CYAN if (x_['t0'] - .03 <= t < x_['t1'] + .05) else (TXT if on else MUT), 1, 'lm')
        x += cv.tw(x_['w'], f) + sp

def frame(t):
    for i, (t0, t1, ss) in enumerate(SC):
        if t0 <= t < t1 or i == len(SC) - 1: break
    cv = Cv(BASE)
    tl = t - t0
    fade = 1. if i in NOFADE else min(ap(tl, 0, .3), 1.)
    SCENES[i](cv, tl, ss)
    if fade < 1:
        # fade in from bg
        ov = Image.new('RGB', (W, H), BG); cv.im = Image.blend(ov, cv.im, fade); cv.d = ImageDraw.Draw(cv.im)
    header(cv); captions(cv, t)
    cv.rr((0, H - 10, W * t / TOTAL, H), 0, fill=CYAN)
    return cv.im

def render_scene(i):
    t0, t1, ss = SC[i]
    n = round((t1 - t0) * FPS)
    tmp = f'sc/s{i:02d}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(frame(t0 + k / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.rename(tmp, f'sc/s{i:02d}.mp4')

if __name__ == '__main__':
    os.makedirs('sc', exist_ok=True)
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            frame(float(ts)).save(f'still_{ts}.jpg', quality=85)
    else:
        for i in map(int, sys.argv[2:]): render_scene(i)
