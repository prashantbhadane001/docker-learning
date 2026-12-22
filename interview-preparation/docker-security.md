# Docker Security

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/15.md)

Practice explaining this question in your own words.

**Extension lab** • Separate three questions. Does the builder need credentials to fetch a private dependency? Does the running application need an API key? Which files should the application be allowed to change? Answer each before choosing a mechanism.

### Build-only credentials

A private dependency may require authentication only while pip runs. In a build stage that already has requirements.txt, a temporary BuildKit mount can provide pip configuration.

```dockerfile
RUN --mount=type=secret,id=pipconf,target=/etc/pip.conf,required=true pip install --no-cache-dir -r requirements.txt
```

For an authorized private index, use `docker build --secret id=pipconf,src=PATH_TO_PRIVATE_CONFIG .` with the actual path outside the context. Avoid commands that echo the credential or copy it into a layer.
