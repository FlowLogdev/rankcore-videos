# Linux Commands Crash Course for Developers — series log
Next part: 5
## Covered (never repeat a command as a main topic)
- Part 1 — Outage map: pwd, ls -la, systemctl status, journalctl -u -n, top, df -h, du -xh -d1 | sort -h, df -i, lsof +L1, ss -tulpn
- Part 2 — 10 weekly commands: ping -c, ip a, dig +short, wget -c, apt update vs upgrade, dpkg -l / rpm -qa, sudo / sudo !!, uname -a / -r, free -h (available), crontab -e (-r danger, full paths)
- Part 3 — Permissions & ownership: id, stat, chmod 755 (numeric), chmod u+x (symbolic), chmod -R + capital X, chown user:group, umask, chmod +t (sticky bit), setfacl / getfacl, chattr +i / lsattr
- Part 4 — Processes & signals: ps aux, pgrep -a, pstree -p, kill (SIGTERM), kill -9 (SIGKILL), kill -HUP, pkill -f, Ctrl+Z / jobs / bg / fg, nohup &, nice / renice
## Related standalone reels already posted (avoid repeating)
- 20 Linux file permissions (r--..rwx, 000..777, 4755 SUID, 2775 SGID, 1777 sticky, chmod, ls -l), Linux under attack (5 commands), SSH hardening 8 steps, tmux, Linux outage map
