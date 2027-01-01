# PowerShell for IT Admins — Day 4: Sort and Select the top N

Topic: `Sort-Object` orders objects by any property; `Select-Object -First` grabs the top rows.
Chain them to answer "what are my worst offenders?"

Files: `RankCore_PowerShell-Day04.mp4` (80s), `RankCore_PowerShell-Day04_cover.png`

## Voiceover script (Kokoro am_michael, speed 0.97)
1. Staring at a process list, trying to eyeball which one is eating all your CPU? PowerShell can rank them for you in a single line.
2. Meet Sort-Object and Select-Object. Sort-Object reorders your results by any property you name. Select-Object -First grabs just the top few. Together they answer one question fast: what are my worst offenders?
3. Watch this. Get-Process hands you every running process. Pipe that into Sort-Object CPU -Descending, so the hungriest jump to the top. Then Select-Object -First 5 keeps only those top five rows.
4. Two things to remember. Sort-Object sorts ascending by default, so add -Descending when you want the biggest first. And always sort before you select, never the other way, or you trim the list before it is even ordered.
5. That's day four. Sort-Object orders by any property, and Select-Object -First takes the top N. Chain them, and you find your worst offenders in seconds.
6. Fifteen days to real PowerShell skills, free, at blog.rankcore.ai. Follow us for more learning, every single day.

## Instagram caption
PowerShell for IT Admins — Day 4: Sort and Select the top N 📊

Squinting at a process list to find what's eating your CPU? PowerShell ranks them in one line.

Sort-Object orders objects by any property, and Select-Object -First grabs the top rows:
→ Get-Process | Sort-Object CPU -Descending | Select-Object -First 5
→ Sort-Object is ascending by default — add -Descending for biggest first
→ Sort THEN Select, never the other way, or you trim before you order

Chain them and your worst offenders surface in seconds.

15 days, one real skill a day — free at blog.rankcore.ai

#powershell #itadmin #sysadmin #windowsserver #devops

## TikTok caption
Stop squinting at the process list 😮‍💨 Get-Process | Sort-Object CPU -Descending | Select-Object -First 5 ranks your top CPU hogs in one line. Sort before Select, always. Day 4 of 15, free → blog.rankcore.ai
#powershell #itadmin #sysadmin #windows #techtok

## YouTube
Title: PowerShell for IT Admins — Day 4: Sort-Object and Select-Object -First (find the top N)

Description:
Day 4 of Learn PowerShell for IT Administrators in 15 Days.

Stop eyeballing the process list to find what's eating your CPU. Sort-Object orders objects by any property and Select-Object -First grabs the top rows, so you can surface your worst offenders in a single line.

In this lesson:
- Sort-Object reorders objects by any property you name
- Select-Object -First grabs just the top few rows
- Get-Process piped into Sort-Object CPU -Descending, then Select-Object -First 5
- Sort-Object is ascending by default — add -Descending for the biggest first
- Chain Sort before Select, never the other way, or you trim the list before it is ordered

Chain them and your worst offenders surface in seconds.

New lesson every day. Free at blog.rankcore.ai

RankCore AI — build. automate. grow.

Tags: powershell, sort-object, select-object, powershell top n, get-process, powershell sort, it administrator, sysadmin, windows server, powershell tutorial, rankcore ai
