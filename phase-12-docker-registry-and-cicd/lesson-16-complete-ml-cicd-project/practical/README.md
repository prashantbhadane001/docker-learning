# Complete ML CI/CD project

From this folder in PowerShell with Docker Desktop running in Linux container mode. Use only synthetic data.



```powershell
docker compose config --quiet
docker compose up --build -d
docker compose ps -a
docker compose logs --tail 40 api
Invoke-RestMethod http://localhost:8000/health
Invoke-RestMethod -Uri "http://localhost:8000/predict" -Method Post -ContentType "application/json" -Body '{"features":[5.1,3.5,1.4,0.2]}'
docker compose down
```
Expect prediction 0 after startup. The demonstration quality gate requires accuracy of at least 0.80. A failed gate stops the build. For a larger model use an approved, versioned artifact.

The nested workflow is inactive in the course repository. For a standalone lab, copy this practical folder including hidden files into a clean directory outside this repo. Review package permissions first. A main branch push publishes the tested image to GHCR. Replace YOUR_USERNAME with your account and create an empty remote before using these commands.

```powershell
git init
git add .
git commit -m "Add containerized ML API and CI pipeline"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/docker-ml-cicd.git
git push -u origin main
```
Review the Actions logs and Packages page. Use the exact SHA printed by the workflow.

```powershell
docker login ghcr.io -u YOUR_USERNAME
docker pull ghcr.io/your_username/docker-ml-cicd:COMMIT_SHA
docker run -d -p 127.0.0.1:8000:8000 ghcr.io/your_username/docker-ml-cicd:COMMIT_SHA
```
