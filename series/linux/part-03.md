# Linux Commands Crash Course for Developers — Part 3: File permissions & ownership
Commands: id, stat, chmod 755, chmod u+x, chmod -R (capital X), chown user:group, umask, chmod +t (sticky bit), setfacl / getfacl, chattr +i / lsattr
Voice: Kokoro am_michael (free). Length 2:14 incl. 1 s cover.

## Script (spoken)
Linux Commands Crash Course for Developers, part three. File permissions and ownership. Ten commands, and the one detail about each that trips people up.
One. id. It shows your user, your user ID, and every group you belong to. Just got added to a new group? It won't show up until you log out and back in.
Two. stat. It shows a file's permissions as a number, like 644, plus the owner and the last change time. Much easier than counting letters.
Three. chmod 755. Read is four, write is two, execute is one. Add them up for owner, group, and others. And remember, a folder needs execute, or nobody can even open it.
Four. chmod u+x. Letters instead of numbers. u+x adds execute just for you. Leave out the u, and everyone gets it.
Five. chmod -R. It changes a whole folder. But chmod -R 755 makes every single file executable. Use a capital X instead. It only adds execute to folders, and to files that already had it.
Six. chown. It changes the owner and the group in one go, user:group. Only root can give a file away, so you'll need sudo.
Seven. umask. It sets the default permissions for new files. The trap? It removes permissions, it doesn't add them. A umask of 022 gives you 644 files and 755 folders.
Eight. The sticky bit, chmod +t. That's why everyone can write to /tmp, but only the owner can delete their own files. Look for the t at the end of the permissions.
Nine. setfacl. It gives one extra user access, without touching the group. Check it with getfacl. A plus sign at the end of the permissions means an ACL is hiding there.
Ten. chattr +i. It makes a file immutable. Even root can't delete it. So if sudo rm says operation not permitted, this is why. Remove it with chattr -i.
That's part three. Save this, and permission denied won't scare you again.
Follow us for more learning, every single day.

## Instagram caption
Linux Commands Crash Course for Developers — Part 3: File permissions & ownership 🔐

"Permission denied" again? These 10 commands fix it:
1. id — your user + groups (new group = log out and back in)
2. stat — permissions as a number (644)
3. chmod 755 — r=4, w=2, x=1. Folders need x
4. chmod u+x — no letter = everyone gets it
5. chmod -R — use capital X, not 755 on everything
6. chown user:group — needs sudo
7. umask — removes bits, never adds (022 → 644/755)
8. chmod +t — sticky bit, why /tmp is safe
9. setfacl / getfacl — a + in ls -l means an ACL
10. chattr +i — even root can't delete it

Save this for the next "Operation not permitted" 💾
Follow @rankcore.ai for more learning, every single day.

#linux #devops #sysadmin #linuxcommands #programming

## YouTube Shorts
Title: Linux Permissions in 2 Minutes: chmod, chown, umask, ACLs (Crash Course Part 3) #shorts
Description:
Linux Commands Crash Course for Developers, Part 3: file permissions and ownership. 10 commands and the one detail about each that trips people up.

1. id - see your user and groups (group changes need a new login)
2. stat - permissions as a number, like 644
3. chmod 755 - read 4, write 2, execute 1; folders need execute
4. chmod u+x - symbolic mode; leave out u and everyone gets it
5. chmod -R - use capital X so plain files do not become executable
6. chown user:group - change owner and group, needs sudo
7. umask - removes permissions from new files (022 gives 644 files, 755 folders)
8. chmod +t - the sticky bit that protects files in /tmp
9. setfacl and getfacl - extra access for one user; a plus sign in ls -l means an ACL
10. chattr +i - immutable files that even root cannot delete

Follow RankCore AI for more learning, every single day.
#linux #devops #shorts
Tags: linux, linux commands, linux permissions, chmod, chown, umask, setfacl, getfacl, chattr, sticky bit, linux for developers, linux crash course, devops, sysadmin, bash, terminal, rankcore ai
Settings: Shorts, Education category, not made for kids, no paid promotion, English.

## TikTok caption
Linux Crash Course Part 3: permissions & ownership 🔐 chmod, chown, umask, sticky bit, ACLs and the file even root can't delete. Save it for the next "permission denied". #linux #devops #sysadmin #coding #learnontiktok
Settings: allow comments, duet and stitch on; add to "Linux Crash Course" playlist.
