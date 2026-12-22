# 2.15 · Interactive containers

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Repeat the server lab and inspect it while running

```powershell
docker run -d --name d03-inspect -p 127.0.0.1:8084:8000 python:3.11-slim python -m http.server 8000 --directory /tmp
docker inspect --format '{{.State.Status}}' d03-inspect
docker inspect --format '{{.State.Pid}}' d03-inspect
docker inspect --format '{{.Config.Image}}' d03-inspect
docker inspect --format '{{json .Config.Cmd}}' d03-inspect
docker exec d03-inspect python -c "print(open('/proc/1/cmdline','rb').read().split(b'\x00'))"
docker stats --no-stream d03-inspect
docker exec -it d03-inspect sh
```

Inside the shell, run `pwd`, `ls`, `cat /etc/os-release`, `uname -r` and `exit`. The server remains alive because exec created an additional shell. The Python process has PID 1 inside the container and can have a different PID on the Linux host.

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8084/
docker logs --tail=5 d03-inspect
docker stop d03-inspect
docker rm d03-inspect
```

**Full saved reading** · [Lesson 03 · Follow a Docker command](../../references/saved-course/lessons/03.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-14-attached-and-detached-mode/README.md) · [Next lesson](../lesson-16-first-python-docker-project/README.md)
