# DevOps Crash Course for Developers — Part 2: Docker basics
Date: 2026-12-04 · Voice: Kokoro am_michael (free) · Length: ~2:35 incl. 1 s cover
Files: DevOps-Crash-Course-Part-2_1080x1920.mp4, Cover_DevOps-Crash-Course-Part-2_1080x1920.png

## Topic
8 steps: image vs container (docker pull nginx:1.28), docker run -d --name web -p 8080:80 (host port first),
Mistake 1: published ports bind 0.0.0.0 and Docker's own iptables rules bypass UFW (use -p 127.0.0.1:8080:80 for local only),
docker ps vs docker ps -a (crashed containers + exit code), docker logs -f (log to stdout), docker exec -it web sh (changes lost on replace),
named volume -v pgdata:/var/lib/postgresql postgres:18 (Postgres 18 image moved its data path), Mistake 2: :latest tag (pin versions),
docker stop / docker rm / --rm, docker system prune (volumes kept unless --volumes).
Verified: Docker Engine 29 current; Docker docs on packet filtering/UFW; postgres 18 image data path change; docker system prune docs.

## Script (spoken)
dev ops Crash Course for Developers, part two. Docker basics. Eight steps to run any app in a container, plus two mistakes that bite almost everyone.

Step one. Images versus containers. An image is the frozen template. A container is a running copy of it. docker pull engine x colon one point two eight downloads the image. You can start many containers from one image.

Step two. Run it. docker run dash d, dash dash name web, dash p eight zero eight zero colon eighty, engine x. Dash d runs it in the background. Dash p maps a port, and the host port always comes first.

Mistake number one. dash p eight zero eight zero colon eighty listens on every network interface. On Linux, Docker writes its own firewall rules, so u f w won't block it. For local only, put one two seven dot zero dot zero dot one in front.

Step three. See what's running. docker p s shows running containers only. A container that crashed is hidden. docker p s dash a shows everything, including the exit code.

Step four. Read the logs. docker logs dash f web follows the output live. So your app should log to standard output, not to a file inside the container.

Step five. Get a shell inside. docker exec dash i t web s h. Great for debugging. But anything you change in there is gone when the container is replaced.

Step six. Keep data in a volume. docker run dash v p g data colon slash var slash lib slash postgres q l, postgres eighteen. Without a volume, docker r m deletes your database with the container. And check the image docs. Postgres eighteen moved its data path.

Mistake number two. The latest tag. It just means whatever was pushed last, so next month the same command can pull a new major version. Pin a version tag, like postgres eighteen.

Step seven. Stop and remove. docker stop web, then docker r m web. For throwaway runs, add dash dash r m, and the container deletes itself when it exits.

Step eight. Free up disk space. docker system prune removes stopped containers, unused networks, dangling images, and build cache. Volumes stay, unless you add dash dash volumes. So read the warning before you type y.

That's part two. Next part, we write our own Dockerfile. Follow us for more learning, every single day.

## Instagram caption
DevOps Crash Course for Developers — Part 2
Docker basics: 8 steps to run any app in a container 👇
1. docker pull nginx:1.28: an image is the template, a container is a running copy
2. docker run -d --name web -p 8080:80 nginx:1.28 (host port first)
3. docker ps -a: crashed containers hide from plain docker ps
4. docker logs -f web: log to stdout, not a file
5. docker exec -it web sh: debug inside (changes vanish on replace)
6. -v pgdata:/var/lib/postgresql: keep data in a named volume (Postgres 18 moved its data path)
7. docker stop + docker rm, or --rm for throwaway runs
8. docker system prune: volumes stay unless you add --volumes
⚠️ Mistake 1: -p 8080:80 listens on every interface and skips UFW. Local only? -p 127.0.0.1:8080:80
⚠️ Mistake 2: :latest is whatever was pushed last. Pin a version tag
Next part: writing your own Dockerfile. Save this and follow @rankcore.ai for more learning, every single day.
#devops #docker #containers #programming #softwaredeveloper

## YouTube
Title: Docker Basics in 8 Steps (DevOps Crash Course Part 2) #shorts
Description: DevOps Crash Course for Developers, Part 2. Docker basics: images vs containers, docker run with -d, --name and -p (host port first), docker ps -a, docker logs -f, docker exec -it, named volumes for your data (the Postgres 18 image moved its data path to /var/lib/postgresql), docker stop, docker rm and --rm, and docker system prune. Plus two mistakes: published ports listen on every interface and bypass UFW (use 127.0.0.1 for local only), and relying on the latest tag instead of pinning a version. Next part: writing your own Dockerfile. Follow RankCore AI for more learning, every single day.
Tags: devops, docker, docker basics, docker tutorial, containers, docker run, docker volumes, docker ports, ufw docker, docker for beginners, devops crash course, software engineering, programming, rankcore ai
Settings: Shorts, category Education, not made for kids, English. Voiceover is AI (Kokoro): set the altered or synthetic content toggle per channel policy.

## TikTok caption
DevOps Crash Course Part 2: Docker basics in 8 steps + 2 mistakes that bite almost everyone (hint: your firewall isn't blocking that port). Save it. Follow for more learning, every single day. #devops #docker #coding #programming #learnontiktok
Settings: comments on, duet/stitch on, AI-generated content label on (AI voiceover).
