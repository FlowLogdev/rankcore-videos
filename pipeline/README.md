# RankCore reel pipeline (1080x1920, 30 fps)

Used by the daily scheduled tasks (Linux 11 AM, Python 12 PM, DevOps 3 PM ET) and by any session that builds a reel.

## Setup in a fresh session
```bash
git clone https://github.com/FlowLogdev/rankcore-videos /home/claude/rankcore-videos   # if not present
pip install --break-system-packages pocketsphinx 2>/dev/null | tail -1
export PIPE=/home/claude/rankcore-videos/pipeline
```
Fonts used: /usr/share/fonts/opentype/inter/Inter-*.otf and DejaVu Sans Mono.

## Build a reel once the MP3 exists
1. `mkdir -p /home/claude/<slug> && cd` there. Copy `$PIPE/align2.py`.
2. Write `script.py` with `P = [...]`, one string per paragraph, the exact words of the voiceover.
   * Display-token syntax: `DISPLAY|spoken_words_underscored` (e.g. `free~-h.|free_dash_h.`). `~` in the display = space.
     Put sentence punctuation inside both parts. Uses rsplit on the last `|`.
   * Add out-of-vocabulary words to `extra={...}` in align2.py as CMU phonemes.
3. `ffmpeg -v error -y -i vo.mp3 -ar 16000 -ac 1 -f s16le vo.raw && python3 align2.py` (prints sentence start times; fix MISSING words).
   `ffprobe -v error -show_entries format=duration -of csv=p=0 vo.mp3 > alen`
4. Write `scenes.py` (one scene per paragraph, last = follow card). See `examples/` for complete, working scenes:
   linux_part2_scenes.py (sidebar + terminal), python_qr_scenes.py (code editor), devops_ssh_scenes.py (step banner + terminal).
   Helpers in common.py: title(), panel(), cv.rr/tx/ln/el/chip, check(), ap(t,t0,dur), mix(), paste_logo(cv,_LF,...), wg(p,word,nth), ps(p,k).
5. `cat $PIPE/common.py scenes.py $PIPE/chrome.py > render.py`
   Stills to check layout: `python3 render.py still 5 20 40` -> still_*.jpg (look at them before rendering!)
   Render: `rm -rf sc && mkdir sc && (seq 0 N | xargs -P 2 -I{} python3 render.py run {})` (N = last scene index)
   `for f in sc/s*.mp4; do echo "file '$f'"; done > l.txt && ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy v.mp4`
6. Cover (1080x1920 PNG): start from `$PIPE/cover_base.py` (gives d, F, im, CY, GOLD, TXT, MUT, GRN, RED + logo). See examples/linux_part2_cover.py.
7. Prepend 1 s cover:
```bash
ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 1.0 -i $C -i v.mp4 -i vo.mp3 -filter_complex "[0:v]format=yuv420p,setsar=1[c];[1:v]setsar=1[m];[c][m]concat=n=2:v=1:a=0[v];[2:a]adelay=1000|1000[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k $O
```
8. Send reel + cover PNG with SendUserFile (display "attach").

## Content rules
* Under 3 minutes. Ends with: "Follow us for more learning, every single day."
* Inter has no emoji/icon glyphs; draw shapes instead. Check, star, arrows are OK.
* Never invent facts, numbers or brand logos. Verify anything current with web search.
* Instagram/TikTok captions: exactly 5 hashtags. YouTube: no angle brackets anywhere (title, description, tags).
