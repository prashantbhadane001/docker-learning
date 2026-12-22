# 9.5 · Docker build secrets

Configuration or code excerpt. Substitute local dependencies before use.

- [Dockerfile.example](Dockerfile.example)

A private package repository may require a token during build. Use RUN --mount=type=secret,id=pip_config,target=/etc/pip.conf,required=true pip install --no-cache-dir -r requirements.txt. Avoid printing or copying credentials. Runtime keys belong in separate secrets.

```powershell
docker build --secret id=pip_config,src=./secrets/pip.conf -t private-app .
```


[Related saved reading and practice](../../../references/saved-course/lessons/15.md) · [Lesson](../README.md)
