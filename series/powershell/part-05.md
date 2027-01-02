# PowerShell for IT Admins — Day 5: Manage Windows services

Topic: `Get-Service` shows a service's status; `Restart-Service -Force` stops and starts it in one line —
even a stuck service with dependents — without ever opening services.msc.

Files: `RankCore_PowerShell-Day05.mp4` (76s), `RankCore_PowerShell-Day05_cover.png`

## Voiceover script (Kokoro am_michael, speed 0.97)
1. The print queue is frozen again, and you are digging through services.msc looking for the Spooler to restart. PowerShell does it in one line.
2. Meet Get-Service and Restart-Service. Get-Service shows the status of any service, running or stopped. Restart-Service stops it and starts it again in a single command, with no GUI and no clicking.
3. Watch this. Run Get-Service -Name Spooler to check its status. Then Restart-Service -Name Spooler -Force. The -Force flag restarts it even when other services depend on it, and PowerShell waits for it to stop, then waits for it to start.
4. Two things to remember. Add -Force when a service has dependents, or the restart can stall waiting for a confirmation. And always run Get-Service first, so you know the status before you touch anything.
5. That's day five. Get-Service shows you the status, and Restart-Service with -Force brings a stuck service back in one line, without ever opening services.msc.
6. Fifteen days to real PowerShell skills, free, at blog.rankcore.ai. Follow us for more learning, every single day.

## Instagram caption
PowerShell for IT Admins — Day 5: Manage Windows services ⚙️

Print queue frozen and you're still hunting through services.msc? PowerShell restarts a stuck service in one line.

Get-Service shows the status, Restart-Service brings it back — no GUI, no clicking:
→ Get-Service -Name Spooler   (check the status first)
→ Restart-Service -Name Spooler -Force
→ -Force restarts it even when other services depend on it

One line, and the Spooler is Running again.

15 days, one real skill a day — free at blog.rankcore.ai

#powershell #itadmin #sysadmin #windowsserver #devops

## TikTok caption
Print queue frozen again? 🖨️ Skip services.msc. Restart-Service -Name Spooler -Force restarts a stuck Windows service in one line — even with dependents. Run Get-Service first to check status. Day 5 of 15, free → blog.rankcore.ai
#powershell #itadmin #sysadmin #windows #techtok

## YouTube
Title: PowerShell for IT Admins — Day 5: Restart-Service and Get-Service (fix a stuck Windows service)

Description:
Day 5 of Learn PowerShell for IT Administrators in 15 Days.

Stop hunting through services.msc when the print queue freezes. Get-Service shows the status of any Windows service, and Restart-Service stops and starts it in a single line — even a stuck service that other services depend on.

In this lesson:
- Get-Service -Name Spooler shows the status before you touch anything
- Restart-Service -Name Spooler -Force stops and starts the service in one command
- The -Force flag restarts a service even when other services depend on it
- PowerShell waits for the service to stop, then waits for it to start
- Always check the status with Get-Service first, so you know what you are changing

One line, no GUI, no clicking — and the Spooler is Running again.

New lesson every day. Free at blog.rankcore.ai

RankCore AI — build. automate. grow.

Tags: powershell, restart-service, get-service, windows service, print spooler, stop service, start service, it administrator, sysadmin, windows server, powershell tutorial, rankcore ai
