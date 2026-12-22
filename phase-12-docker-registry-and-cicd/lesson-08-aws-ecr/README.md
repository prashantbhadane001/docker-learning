# 12.8 · AWS ECR

> Partial chat material and saved reading. This page is an index and study aid. The linked chapter preserves its own numbering.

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


**Full saved reading** · [Lesson 17 · Registry and continuous integration](../../references/saved-course/lessons/17.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-07-github-container-registry/README.md) · [Next lesson](../lesson-09-introduction-to-cicd/README.md)
