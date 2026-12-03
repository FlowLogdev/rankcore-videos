# DevOps Crash Course for Developers — Part 1: Git workflow for teams
Date: 2026-12-03 · Voice: Kokoro am_michael (free) · Length: ~2:09 incl. 1 s cover
Files: DevOps-Crash-Course-Part-1_1080x1920.mp4, Cover_DevOps-Crash-Course-Part-1_1080x1920.png

## Topic
8 steps: fresh main (git switch main + git pull), short-lived branch (git switch -c), stage on purpose (git add -p vs git add . / .env),
small commits with clear messages, git push -u once, pull request + protected main, sync with git fetch + git rebase origin/main (own branch only),
Mistake 1: --force-with-lease never --force after a rebase; Step 8 + Mistake 2: squash merge makes git branch -d say "not fully merged", confirm PR merged then -D.

## Script (spoken)
dev ops Crash Course for Developers, part one. The Git workflow real teams use, in eight steps, plus the two mistakes that break things for everyone.

Step one. Start from a fresh main. git switch main, then git pull. Branch off a stale main, and you start with old code and future merge conflicts.

Step two. One short-lived branch per task. git switch dash c feature slash login. Merge it within a day or two. Long-lived branches are where conflicts grow.

Step three. Stage on purpose. git add dash p walks through every change, piece by piece, so you choose what goes in. git add dot happily commits debug code, and dot env files full of secrets.

Step four. Small commits, clear messages. Say what changed and why. fix login redirect loop beats w i p. Your teammates read these when something breaks.

Step five. Push, and set the upstream once. git push dash u origin feature slash login. After that, plain git push and git pull know where to go.

Step six. Open a pull request. A teammate reviews it, and c i runs your tests. Protect main with a branch rule, so nobody can push to it directly. Not even you.

Step seven. Main moved while you worked? git fetch, then git rebase origin slash main. Your commits replay on top of the latest main. But only rebase your own branch. Rebasing a shared branch rewrites history for everyone.

Mistake number one. A rebase changes commit i ds, so a normal push gets rejected. Don't reach for dash dash force. Use dash dash force with lease. It refuses to push if someone added commits you haven't seen.

Step eight. After the merge, clean up. Switch to main, pull, then git branch dash d feature slash login. Mistake number two. With squash merges, lowercase d says the branch is not fully merged. Confirm the pull request merged, then use capital d.

That's part one. Save this for your next pull request. Follow us for more learning, every single day.

## Instagram caption
DevOps Crash Course for Developers — Part 1
The Git workflow real teams use, in 8 steps 👇
1. git switch main + git pull: start fresh
2. git switch -c feature/login: one short-lived branch per task
3. git add -p: stage on purpose (git add . ships your .env)
4. Small commits, clear messages
5. git push -u origin feature/login: set upstream once
6. Pull request + protected main
7. git fetch + git rebase origin/main (your own branch only)
8. Clean up with git branch -d
⚠️ Mistake 1: after a rebase, use --force-with-lease, never --force
⚠️ Mistake 2: squash merges make -d say "not fully merged". Confirm the PR merged, then -D
Save this for your next pull request. Follow @rankcore.ai for more learning, every single day.
#devops #git #github #programming #softwaredeveloper

## YouTube
Title: Git Workflow for Teams in 8 Steps (DevOps Crash Course Part 1) #shorts
Description: DevOps Crash Course for Developers, Part 1. The Git workflow real teams use: start from a fresh main, one short-lived branch per task, git add -p instead of git add dot, small commits with clear messages, git push -u once, pull requests with a protected main branch, and git rebase origin/main to stay in sync. Plus two mistakes: plain --force after a rebase (use --force-with-lease) and git branch -d refusing after a squash merge (confirm the PR merged, then use -D). Follow RankCore AI for more learning, every single day.
Tags: devops, git, github, git workflow, git rebase, force with lease, pull request, branch protection, git for beginners, devops crash course, software engineering, programming, rankcore ai
Settings: Shorts, category Education, not made for kids, no altered or synthetic content disclosure needed for a real narration (AI voice: disclose per channel policy), English.

## TikTok caption
DevOps Crash Course Part 1: the Git workflow real teams use, 8 steps + 2 mistakes that break things for everyone. Save it for your next PR. Follow for more learning, every single day. #devops #git #github #coding #learnontiktok
Settings: comments on, duet/stitch on, AI-generated content label on (AI voiceover).
