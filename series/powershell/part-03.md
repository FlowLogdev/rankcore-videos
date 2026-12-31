# PowerShell for IT Admins — Day 3: Filter with Where-Object

Topic: `Where-Object` keeps only the objects that match a condition, using named comparison
operators (`-eq`, `-ne`, `-gt`, `-lt`, `-like`, `-match`) instead of symbols like `==` or `>`.

Files: `RankCore_PowerShell-Day03.mp4` (78s), `RankCore_PowerShell-Day03_cover.png`

## Voiceover script (Kokoro am_michael, speed 0.97)
1. Scrolling through the Services console, squinting to find which ones are actually running? In PowerShell, one line filters that whole list for you.
2. Meet Where-Object. It keeps only the objects that match your condition, and throws the rest away. But here is the catch. PowerShell does not use equals equals, or the greater than sign. It uses named operators instead.
3. Watch this. Get-Service hands you every service on the machine. Pipe that into Where-Object Status -eq Running, and you get back only the running ones. -eq simply means equals.
4. The operators are the whole game. -eq and -ne test equal and not equal. -gt and -lt compare greater and less than. -like matches a wildcard with a star, and -match takes a regular expression.
5. That is day three. Where-Object filters the pipeline by a condition, using named operators instead of symbols. Learn these six, and you can filter almost anything.
6. Fifteen days to real PowerShell skills, free, at blog.rankcore.ai. Follow us for more learning, every single day.

## Instagram caption
PowerShell for IT Admins — Day 3: Filter with Where-Object 🔍

Still scrolling the Services console to find what's actually Running? PowerShell filters the whole list in one line.

Where-Object keeps only the objects that match a condition — and it uses named operators, never == or >:
→ Get-Service | Where-Object Status -eq 'Running' — only the running services
→ -eq -ne -gt -lt for equal, not equal, greater, less
→ -like for wildcards (*), -match for regex

Learn the six operators once and you can filter anything in the pipeline.

15 days, one real skill a day — free at blog.rankcore.ai

#powershell #itadmin #sysadmin #windowsserver #devops

## TikTok caption
Stop scrolling the Services GUI 😮‍💨 In PowerShell, Get-Service | Where-Object Status -eq 'Running' filters it in one line — named operators, not == or >. Day 3 of 15, free → blog.rankcore.ai
#powershell #itadmin #sysadmin #windows #techtok

## YouTube
Title: PowerShell for IT Admins — Day 3: Filter with Where-Object (-eq, -ne, -gt, -like, -match)

Description:
Day 3 of Learn PowerShell for IT Administrators in 15 Days.

Stop scrolling the Services console to find what's running. Where-Object filters the pipeline by a condition, keeping only the objects that match — and PowerShell uses named operators instead of symbols like == or the greater-than sign.

In this lesson:
- Where-Object keeps only the objects that match a condition
- Get-Service piped into Where-Object Status -eq 'Running' for only the running services
- The six operators: -eq, -ne, -gt, -lt, -like and -match
- -like for wildcards with a star, -match for a regular expression

Learn the six operators once and you can filter anything in the pipeline.

New lesson every day. Free at blog.rankcore.ai

RankCore AI — build. automate. grow.

Tags: powershell, where-object, powershell filter, powershell operators, get-service, it administrator, sysadmin, windows server, powershell tutorial, rankcore ai
