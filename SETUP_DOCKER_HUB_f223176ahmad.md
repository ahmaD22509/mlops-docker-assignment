# 🐳 DOCKER HUB SETUP - f223176ahmad

## Complete Setup Guide for Automatic Docker Push

---

## 📝 STEP 1: Create Docker Hub Access Token

1. **Go to your Docker Hub account settings:**
   - Link: https://app.docker.com/accounts/f223176ahmad
   - OR: https://hub.docker.com/settings/personal-access-tokens

2. **Click: "Personal Access Tokens"**

3. **Click: "Generate new token"**

4. **Fill in details:**
   - Token name: `github-iris-api`
   - Access Permissions: Check ✓ "Read & Write"

5. **Click: "Generate"**

6. **⚠️ COPY THE TOKEN IMMEDIATELY**
   - This appears only once!
   - Example format: `dckr_pat_xxxxxxxxxxxxx`
   - Save it in a text file for now

---

## 🔐 STEP 2: Add GitHub Secrets

Your GitHub repo: https://github.com/ahmaD22509/mlops-docker-assignment

1. **Click:** Settings tab
2. **Click:** "Secrets and variables" → "Actions"
3. **Click:** "New repository secret"

### Secret 1:
- **Name:** `DOCKER_USERNAME`
- **Value:** `f223176ahmad`
- **Click:** Add secret

### Secret 2:
- **Name:** `DOCKER_PASSWORD`
- **Value:** `[paste your token here]`
- **Click:** Add secret

---

## ✅ STEP 3: Verify Setup

Go to: GitHub Settings → Secrets
You should see:
- ✓ DOCKER_USERNAME = f223176ahmad
- ✓ DOCKER_PASSWORD = (hidden)

---

## 🚀 STEP 4: Trigger Build

Once secrets are added:

**Option A: Automatic trigger**
- Just push code to GitHub: `git push`
- Workflow triggers automatically

**Option B: Manual trigger**
1. Go to: https://github.com/ahmaD22509/mlops-docker-assignment/actions
2. Click: "Build and Push Docker Image to Docker Hub"
3. Click: "Run workflow" → "Run workflow"

**Wait 2-3 minutes...**

---

## ✨ STEP 5: Verify on Docker Hub

After workflow completes:

1. Go to: https://app.docker.com/accounts/f223176ahmad
2. Click: "Repositories"
3. You should see: **iris-ml-api**
   - With tags: `latest` and `v1.0`

---

## 🎉 STEP 6: Pull & Run Your Image

Once on Docker Hub, anyone can run:

```bash
docker pull f223176ahmad/iris-ml-api:latest
docker run -p 5000:5000 f223176ahmad/iris-ml-api:latest
```

---

## 📊 COMPLETE PROCESS SUMMARY

```
1. Create access token on Docker Hub
   ↓
2. Add DOCKER_USERNAME & DOCKER_PASSWORD to GitHub Secrets
   ↓
3. Push code OR manually trigger workflow
   ↓
4. GitHub Actions builds Docker image
   ↓
5. Image pushed to: f223176ahmad/iris-ml-api
   ↓
6. Image publicly available on Docker Hub!
```

---

## ⏱️ TIMELINE

- Token creation: 1 minute
- GitHub secrets setup: 2 minutes  
- Workflow build & push: 3-5 minutes
- **Total: ~10 minutes**

---

## 🆘 TROUBLESHOOTING

### Workflow fails with "Authentication failed"
→ Check DOCKER_USERNAME and DOCKER_PASSWORD are correct in GitHub Secrets

### Can't find token after creation
→ You must copy immediately (appears only once!)
→ Generate a new one if lost

### Image not showing on Docker Hub
→ Wait 5 minutes and refresh
→ Check GitHub Actions "Run workflow" logs for errors

### Need to find your Docker Hub page
→ https://app.docker.com/accounts/f223176ahmad

---

## 🔗 IMPORTANT LINKS

- Your GitHub Repo: https://github.com/ahmaD22509/mlops-docker-assignment
- GitHub Secrets Config: https://github.com/ahmaD22509/mlops-docker-assignment/settings/secrets/actions
- GitHub Actions: https://github.com/ahmaD22509/mlops-docker-assignment/actions
- Your Docker Hub: https://app.docker.com/accounts/f223176ahmad
- Docker Hub Repositories: https://hub.docker.com/repositories

---

**Created:** April 17, 2026
**Status:** Ready for setup
**Username:** f223176ahmad
