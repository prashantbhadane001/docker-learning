# Permission Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/15.md)

# Lesson 15 · Protect credentials and limit permissions

**Extension lab** • Separate three questions. Does the builder need credentials to fetch a private dependency? Does the running application need an API key? Which files should the application be allowed to change? Answer each before choosing a mechanism.


The lab uses environment variables for local convenience. A runtime secret can instead appear as a file available only to a selected service. In an isolated practice folder, create a dummy file named demo.txt and a compose.yaml with this content.

```yaml
services:
  reader:
    image: python:3.11-slim
    secrets: [demo]
    command: ["python", "-c", "from pathlib import Path; print(Path('/run/secrets/demo').is_file())"]
secrets:
  demo:
    file: ./demo.txt
```

```powershell
Set-Content demo.txt 'dummy-value'
docker compose run --rm reader
```

Expect True. The program checks presence without printing contents. Local file-based secrets still need protection on the host. For an authenticated package install, use a BuildKit secret mount during RUN. Avoid putting credentials in ARG, ENV or COPY. Keep real files out of Git and the build context.

**Audit the chat API** • Check the runtime UID with `docker compose exec api id`. Only the API should publish a port. Review image scans, update base images and lock tested dependencies before release.




### Runtime permissions

```powershell
docker run --rm --user 10001 --read-only --tmpfs /tmp:rw,size=16m --cap-drop ALL python:3.11-slim python -c "from pathlib import Path; Path('/tmp/probe').write_text('ok'); print('temporary write succeeded')"
```

Writing to /tmp is intentional. For a real service, inventory upload directories, package caches and database locations before making the root filesystem read-only. Restrict mounts, avoid privileged mode and leave the Docker socket outside the container.

**Release review** • Record base provenance, dependency lock files, a software bill of materials and image scan results. Verify release signatures or attestations through the organization's approved process. If a credential appears in an image, revoke or rotate it promptly and rebuild without it. Deleting a file in a later layer leaves earlier copies accessible.
