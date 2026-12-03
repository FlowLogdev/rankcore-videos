# Daily course task (run by the scheduled tasks)
Course = linux | python | devops (given in the task prompt).
1. Setup: see pipeline/README.md. `cd /home/claude/rankcore-videos && git pull`.
2. Read series/<course>.md -> next part number N and everything already covered.
3. Pick ONE coherent lesson for Part N that is new (no repeats), practical, beginner-to-intermediate, and builds on earlier parts.
   Verify any fact that can change (versions, defaults, deprecations) with web search.
4. Write the ElevenLabs script (spoken text only, 90-150 s when read, max ~2,000 characters):
   first line "<Course> Crash Course for Developers, part N." ... last line "Follow us for more learning, every single day."
   Each item: what it does + the one detail that trips people up.
5. Voiceover (FREE, no ElevenLabs): save the spoken text to script.txt in /home/claude/<slug>, then
   `python3 $PIPE/tts.py script.txt vo.mp3` (Kokoro, voice am_michael, auto-downloads the model from GitHub).
   Write numbers/symbols as they should be spoken (e.g. "ls dash l", "sudo bang bang"); on-screen text can show the real command.
6. Build the full reel + cover yourself following pipeline/README.md steps 2-7 (script.py tokens must match the spoken words).
   Check stills before the full render. Keep it under 3 minutes. Copy the reel and cover into series/<course>/ only if under 25 MB each, otherwise skip.
7. Save series/<course>/part-NN.md (script, IG caption, YouTube title/description/tags/settings, TikTok caption/settings).
   Update series/<course>.md (Covered list, Next part N+1). Commit and push (git pull --rebase, then git -c push.negotiate=true push origin HEAD:main).
8. Send the reel MP4 and cover PNG with SendUserFile (display "attach"), then a SendUserMessage:
   "<Course> Part N is ready" + topic + Instagram caption + YouTube title/description/tags + TikTok caption. Never post anywhere.
Captions: Instagram + TikTok exactly 5 hashtags, IG caption starts with "<Course> Commands/Crash Course for Developers — Part N".
YouTube: no angle brackets anywhere.
