# Docker Hub Setup Guide

## 🐳 Automatic Docker Build & Push with GitHub Actions

Your project now has **automated CI/CD** to build and push to Docker Hub!

---

## 📋 SETUP STEPS

### Step 1: Create Docker Hub Account
1. Go to: https://hub.docker.com
2. Sign up for free account
3. Create Docker Hub username (e.g., `yourusername`)

### Step 2: Generate Docker Hub Access Token
1. Log in to Docker Hub
2. Go to: Account Settings → Security → Access Tokens
3. Click "New Access Token"
4. Name: `github-actions`
5. Copy the token (save it somewhere safe!)

### Step 3: Add GitHub Secrets
1. Go to your GitHub repo: https://github.com/ahmaD22509/mlops-docker-assignment
2. Click: Settings → Secrets and variables → Actions
3. Click: "New repository secret"

**Add TWO secrets:**

**Secret 1:**
- Name: `DOCKER_USERNAME`
- Value: `your-docker-hub-username`

**Secret 2:**
- Name: `DOCKER_PASSWORD`
- Value: `your-docker-hub-access-token`

✅ Save both secrets

### Step 4: Trigger the Workflow
Once secrets are added, the workflow will automatically:
- Build your Docker image
- Push to Docker Hub as `yourusername/iris-ml-api:latest`
- Create a GitHub Release with build details

**OR manually trigger:**
1. Go to GitHub Actions tab
2. Click "Build and Push Docker Image to Docker Hub"
3. Click "Run workflow"

---

## 📊 WORKFLOW FEATURES

The GitHub Actions workflow automatically:

✅ Checkout code from GitHub  
✅ Set up Docker build environment  
✅ Login to Docker Hub with your credentials  
✅ Build Docker image  
✅ Push to Docker Hub with tags:
   - `yourusername/iris-ml-api:latest`
   - `yourusername/iris-ml-api:v1.0`
✅ Cache Docker layers for faster builds  
✅ Test the built image  
✅ Create GitHub Release on success  

---

## 🚀 AFTER SETUP

### Pull Image from Docker Hub
```bash
docker pull yourusername/iris-ml-api:latest
```

### Run Your Container
```bash
docker run -p 5000:5000 yourusername/iris-ml-api:latest
```

### Test API
```bash
curl http://localhost:5000/
```

---

## 📍 WORKFLOW LOCATION

`.github/workflows/docker-build-push.yml`

---

## ✨ WHAT HAPPENS ON EACH PUSH

Every time you push to `master` or `main` branch:

1. GitHub Actions workflow triggers automatically
2. Docker image builds on GitHub's servers
3. Image uploaded to your Docker Hub account
4. Ready to pull and deploy anywhere!

---

## 🎯 COMPLETE PROCESS

```
You push code to GitHub
     ↓
GitHub Actions workflow triggers
     ↓
Docker image builds
     ↓
Image pushed to Docker Hub
     ↓
Available globally: docker pull yourusername/iris-ml-api:latest
     ↓
Deploy anywhere with Docker!
```

---

## 🔐 IMPORTANT SECURITY NOTE

- ✅ Secrets are encrypted
- ✅ Never exposed in logs
- ✅ Only used by GitHub Actions
- ✅ Safe to push to public repo

---

## 🆘 TROUBLESHOOTING

### "Authentication failed"
→ Check that `DOCKER_USERNAME` and `DOCKER_PASSWORD` are correct

### "Build failed"
→ Check workflow logs in GitHub Actions tab

### "Image not appearing in Docker Hub"
→ Wait a few minutes for push to complete
→ Refresh your Docker Hub profile

---

## 📝 QUICK REFERENCE

| Step | Action |
|------|--------|
| 1 | Create Docker Hub account |
| 2 | Generate access token |
| 3 | Add secrets to GitHub repo |
| 4 | Push code (workflow auto-triggers) |
| 5 | Image appears on Docker Hub |
| 6 | `docker pull yourusername/iris-ml-api` |

**Total Setup Time:** ~5 minutes ⏱️

---

**Created:** April 17, 2026  
**Status:** ✅ Ready for automatic deployment
