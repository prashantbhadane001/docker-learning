# Docker Cicd

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/17.md)

Practice explaining this question in your own words.

**Extension lab** • A Git repository stores the source used to create a build. A registry stores the packaged image. Pushing a Dockerfile to GitHub by itself does not upload a runnable image.

### Local release rehearsal

From labs/chat-api in a Git checkout with committed changes, run the following.

```powershell
$revision = git rev-parse --short HEAD
docker build --pull -t "chat-api:$revision" .
docker run --rm "chat-api:$revision" python -c "import fastapi, psycopg, redis, uvicorn"
docker image inspect "chat-api:$revision" --format '{{.Id}}'
```

An import check alone cannot prove the database is reachable. Run the Phase 4 POST and GET checks on a disposable stack before promoting a candidate.

**Registry sequence** • For an authorized release, sign in with `docker login`, use `docker tag` to add a registry and repository prefix, then `docker push` the versioned reference. Save the returned digest with the commit and migration version. Public repositories expose the packaged content. Keep publishing credentials out of pull request jobs.

**CI exercise** • The GitHub copy includes a local build and smoke test workflow. It starts disposable services, checks the database and cache responses and cleans up. Read the workflow before enabling Actions. Extend it with a separate approved release job for your own registry.
