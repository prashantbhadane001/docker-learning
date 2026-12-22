# 12.8 · AWS ECR

No standalone project recovered for this lesson.

ECR stores images. EC2 runs virtual machines. Creating AWS resources can cost money. Use your own account ID, authorized AWS CLI session and correct region.

```powershell
$Region = "ap-south-1"
$AccountId = "123456789012"
$Repository = "ai-chatbot"
aws ecr create-repository --repository-name $Repository --region $Region
$Registry = "$AccountId.dkr.ecr.$Region.amazonaws.com"
aws ecr get-login-password --region $Region | docker login --username AWS --password-stdin $Registry
docker tag ai-chatbot:latest "$Registry/${Repository}:1.0.0"
docker push "$Registry/${Repository}:1.0.0"
```


[Related saved reading and practice](../../../references/saved-course/lessons/17.md) · [Lesson](../README.md)
