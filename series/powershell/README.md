# Learn PowerShell for IT Administrators in 15 Days

Daily reel series for RankCore AI (Instagram / TikTok / YouTube). Blue PowerShell theme,
terminal/code-card look, Kokoro `am_michael` voiceover (speed 0.97), pain-point hook in the
first 3s, CTA to `blog.rankcore.ai`.

## Source of truth
`days.json` holds the full 15-lesson curriculum **and** `progress_next_day` (the next day to cook).

The scheduled task reads `/home/claude/pscourse/days.json`, which lives in the ephemeral
workspace. If the workspace is reset (it was on 2026-12-29, wiping the original file on the
series' first run), restore it from this committed copy before cooking:

```bash
mkdir -p /home/claude/pscourse
cp /home/claude/rankcore-videos/series/powershell/days.json /home/claude/pscourse/days.json
```

Then follow the task prompt as usual, and after delivering, bump `progress_next_day` in **both**
`/home/claude/pscourse/days.json` and this committed copy, and commit the repo copy so the next
run survives another reset.

## Build pipeline
Same pipeline as the other series — see `../../pipeline/README.md`. Day 1 was built with
`scenes.py` (6 scenes: hook, verb-noun pattern, Get-Command terminal, Get-Help terminal, recap,
CTA) + the cover prepended as a 1.2s clip, audio delayed 1200ms.

## Parts
- part-01.md — Day 1: Find any command (Verb-Noun, Get-Command, Get-Help)
- part-02.md — Day 2: The pipeline passes objects (Select-Object, Get-Member)
