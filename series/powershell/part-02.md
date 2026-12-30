# PowerShell for IT Admins — Day 2: The pipeline passes objects

Topic: The PowerShell pipeline passes real objects, not plain text. Select by property name with
`Select-Object`, and discover any object's members with `Get-Member` — no `grep`/`cut`/`awk` parsing.

Files: `RankCore_PowerShell-Day02.mp4` (72s), `RankCore_PowerShell-Day02_cover.png`

## Voiceover script (Kokoro am_michael, speed 0.97)
1. Ever piped a command in bash, then spent five minutes with grep, cut and awk just to pull one column out? On Windows, PowerShell makes that pain disappear.
2. Here is why. In bash, the pipe passes plain text, so you parse strings by hand. In PowerShell, the pipe passes real objects. Every item keeps its properties, so you just ask for them by name.
3. Watch this. Get-Process hands you live process objects. Pipe that into Select-Object Name, C P U, and I D, and you get a clean table of exactly the columns you asked for. No cut, no awk.
4. Not sure what properties an object has? Pipe it into Get-Member. It lists every property and method on whatever is flowing through the pipe, so you never have to guess.
5. That is day two. The pipeline passes objects, not text. Select-Object picks the fields you want, and Get-Member shows you everything that is there.
6. Fifteen days to real PowerShell skills, free, at blog.rankcore.ai. Follow us for more learning, every single day.

## Instagram caption
PowerShell for IT Admins — Day 2: The pipeline passes OBJECTS 🧩

In bash, the pipe passes plain text — so you burn minutes on grep, cut and awk just to grab one column.

PowerShell is different: the pipe passes real objects, with their properties attached. So you select by name:
→ Get-Process | Select-Object Name, CPU, Id — exactly the columns you want, no parsing
→ Get-Process | Get-Member — lists every property and method on the object, so you never guess

Learn the pipeline once and the whole shell opens up.

15 days, one real skill a day — free at blog.rankcore.ai

#powershell #itadmin #sysadmin #windowsserver #devops

## TikTok caption
Stop parsing text with grep + awk 😮‍💨 In PowerShell the pipe passes OBJECTS — Select-Object picks columns by name, Get-Member shows you everything. Day 2 of 15, free → blog.rankcore.ai
#powershell #itadmin #sysadmin #windows #techtok

## YouTube
Title: PowerShell for IT Admins — Day 2: The Pipeline Passes OBJECTS (Select-Object + Get-Member)

Description:
Day 2 of Learn PowerShell for IT Administrators in 15 Days.

In bash the pipe passes plain text, so you parse it by hand with grep, cut and awk. In PowerShell the pipe passes real objects — every item keeps its properties, so you select by name instead of carving up strings.

In this lesson:
- Why the PowerShell pipeline passes objects, not text
- Get-Process piped into Select-Object Name, CPU, Id for exactly the columns you want
- Get-Process piped into Get-Member to list every property and method on an object
- No cut, no awk — filter and select by property name

Learn the pipeline once and the rest of the shell opens up.

New lesson every day. Free at blog.rankcore.ai

RankCore AI — build. automate. grow.

Tags: powershell, powershell pipeline, select-object, get-member, powershell objects, it administrator, sysadmin, windows server, powershell tutorial, rankcore ai
