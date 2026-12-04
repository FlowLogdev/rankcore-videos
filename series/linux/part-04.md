# Linux Commands Crash Course for Developers — Part 4: Processes & signals
Commands: ps aux, pgrep -a, pstree -p, kill (SIGTERM), kill -9 (SIGKILL), kill -HUP, pkill -f, Ctrl+Z / jobs / bg / fg, nohup &, nice / renice
Voice: Kokoro am_michael (free). Length 2:15 incl. 1 s cover.

## Script (on-screen form)
Linux Commands Crash Course for Developers, part four. Processes and signals. Ten commands to find, stop, and control anything running on your server.
One. ps aux. It lists every process, with its process ID, CPU, and memory. The trap? ps aux | grep always finds one extra line. That's the grep itself.
Two. pgrep. It finds processes by name and prints just their IDs. Add -a to see the full command. And no extra grep line.
Three. pstree -p. It shows who started what, as a tree. Kill only the parent, and its children can keep running, adopted by PID 1.
Four. kill. Here's the surprise. kill doesn't kill. It sends a signal. By default that's SIGTERM, number fifteen, a polite request to clean up and exit.
Five. kill -9. That's SIGKILL. It can't be caught or ignored, so there's no cleanup. Lock files and half-written data stay behind. Try plain kill first, wait a few seconds, then use -9.
Six. kill -HUP. Many daemons, like nginx, reload their config on HUP without a restart. But check first. For programs that don't handle it, HUP just ends them.
Seven. pkill -f. It kills by name, no ID needed. But -f matches the whole command line. So pkill -f python stops every Python script on the box. Preview it with pgrep -af first.
Eight. Ctrl+Z, jobs, bg, and fg. Ctrl+Z doesn't stop a program for good. It pauses it. Type bg to resume it in the background, or fg to bring it back. And jobs lists them all.
Nine. nohup. Start a long job with nohup and an ampersand, and it keeps running after you log out. Just an ampersand? It can die when your SSH session closes. And the output lands in nohup.out, so redirect it.
Ten. nice and renice. Nice values run from -20 to 19. Higher means nicer, so lower priority. Anyone can make a process nicer, but only root can raise its priority.
That's part four. Save this for the next frozen server.
Follow us for more learning, every single day.

## Script (as sent to TTS)
Linux Commands Crash Course for Developers, part four. Processes and signals. Ten commands to find, stop, and control anything running on your server.
One. p s aux. It lists every process, with its process ID, c p u, and memory. The trap? p s aux into grep always finds one extra line. That's the grep itself.
Two. p grep. It finds processes by name and prints just their IDs. Add dash a to see the full command. And no extra grep line.
Three. p s tree dash p. It shows who started what, as a tree. Kill only the parent, and its children can keep running, adopted by p i d one.
Four. kill. Here's the surprise. kill doesn't kill. It sends a signal. By default that's sig term, number fifteen, a polite request to clean up and exit.
Five. kill dash nine. That's sig kill. It can't be caught or ignored, so there's no cleanup. Lock files and half-written data stay behind. Try plain kill first, wait a few seconds, then use dash nine.
Six. kill dash hup. Many daemons, like engine x, reload their config on hup without a restart. But check first. For programs that don't handle it, hup just ends them.
Seven. p kill dash f. It kills by name, no ID needed. But dash f matches the whole command line. So p kill dash f python stops every Python script on the box. Preview it with p grep dash a f first.
Eight. control z, jobs, b g, and f g. control z doesn't stop a program for good. It pauses it. Type b g to resume it in the background, or f g to bring it back. And jobs lists them all.
Nine. no hup. Start a long job with no hup and an ampersand, and it keeps running after you log out. Just an ampersand? It can die when your s s h session closes. And the output lands in no hup dot out, so redirect it.
Ten. nice and renice. Nice values run from minus twenty to nineteen. Higher means nicer, so lower priority. Anyone can make a process nicer, but only root can raise its priority.
That's part four. Save this for the next frozen server.
Follow us for more learning, every single day.

## Instagram caption
Linux Commands Crash Course for Developers — Part 4: Processes & signals ⚙️

Frozen app? Runaway script? These 10 commands put you back in control:
1. ps aux — every process (ps aux | grep always finds the grep itself)
2. pgrep -a — find by name, no extra grep line
3. pstree -p — kill only the parent and children can live on under PID 1
4. kill — doesn't kill, it sends SIGTERM (15), a polite request
5. kill -9 — SIGKILL, no cleanup. Last resort
6. kill -HUP — reloads config for daemons like nginx, ends programs that don't handle it
7. pkill -f — matches the whole command line. Preview with pgrep -af
8. Ctrl+Z, jobs, bg, fg — Ctrl+Z pauses, it doesn't quit
9. nohup … & — survives logout. Redirect the output
10. nice / renice — higher = nicer = lower priority. Only root can go lower

Save this for the next frozen server 💾
Follow @rankcore.ai for more learning, every single day.

#linux #devops #sysadmin #linuxcommands #programming

## YouTube Shorts
Title: Linux Processes and Signals in 2 Minutes: kill, kill -9, pkill, nohup (Crash Course Part 4) #shorts
Description:
Linux Commands Crash Course for Developers, Part 4: processes and signals. 10 commands and the one detail about each that trips people up.

1. ps aux - list every process; piping it into grep always shows the grep itself
2. pgrep -a - find processes by name with the full command, no extra grep line
3. pstree -p - see parents and children; kill only the parent and children can keep running under PID 1
4. kill - sends SIGTERM (15) by default, a polite request to clean up and exit
5. kill -9 - SIGKILL cannot be caught, so there is no cleanup; use it last
6. kill -HUP - many daemons like nginx reload their config; programs without a handler just exit
7. pkill -f - matches the whole command line; preview with pgrep -af first
8. Ctrl+Z, jobs, bg, fg - Ctrl+Z pauses a job, bg resumes it in the background, fg brings it back
9. nohup with an ampersand - keeps a job running after logout; redirect the output or it goes to nohup.out
10. nice and renice - nice values run from -20 to 19; higher means lower priority, only root can lower it

Follow RankCore AI for more learning, every single day.
#linux #devops #shorts
Tags: linux, linux commands, linux processes, kill command, kill -9, sigterm, sigkill, pkill, pgrep, ps aux, nohup, nice, renice, bg fg jobs, linux for developers, linux crash course, devops, sysadmin, rankcore ai
Settings: Shorts, Education category, not made for kids, no paid promotion, English.

## TikTok caption
Linux Crash Course Part 4: processes & signals ⚙️ Why kill doesn't kill, when to use kill -9, the pkill -f trap and how to keep jobs alive after logout. Save it for the next frozen server. #linux #devops #sysadmin #coding #learnontiktok
Settings: allow comments, duet and stitch on; add to "Linux Crash Course" playlist.
