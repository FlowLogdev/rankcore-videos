# Daily course task (run by the scheduled tasks)
Course = linux | python | devops (given in the task prompt).
1. Setup: see pipeline/README.md. `cd /home/claude/rankcore-videos && git pull`.
2. Read series/<course>.md -> next part number N and everything already covered.
3. Pick ONE coherent lesson for Part N that is new (no repeats), practical, beginner-to-intermediate, and builds on earlier parts.
   Verify any fact that can change (versions, defaults, deprecations) with web search.
4. Write the ElevenLabs script (spoken text only, 90-150 s when read, max ~2,000 characters):
   first line "<Course> Crash Course for Developers, part N." ... last line "Follow us for more learning, every single day."
   Each item: what it does + the one detail that trips people up.
5. Generate the audio with the ElevenLabs connector: creative_generate_speech, voice_id c6SfcYrb2t09NHXiT80T (Jarnathan),
   model_id eleven_v4, generations_count 1, prompt = the script text only. One call only; never retry (it charges again).
   If credits are insufficient (account_get_usage), skip audio and say so in the notification.
6. Save series/<course>/part-NN.md (script, ElevenLabs flow link, IG caption, YouTube title/description/tags/settings, TikTok caption/settings).
   Update series/<course>.md (Covered list, Next part N+1). Commit and push (git -c push.negotiate=true push origin HEAD:main).
7. Final message (and push notification): "<Course> Part N is ready" + topic, the ElevenLabs link to download the MP3, and all captions.
   Tell the user: reply in this session with the MP3 and the reel + cover get built here (follow pipeline/README.md).
Captions: Instagram + TikTok exactly 5 hashtags, IG caption starts with "<Course> Commands/Crash Course for Developers — Part N".
YouTube: no angle brackets anywhere.
