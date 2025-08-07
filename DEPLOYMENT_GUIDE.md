# 🚀 Free Deployment Guide for ShRish Group API

## Step-by-Step Instructions for Free Hosting

### Option 1: Railway.dev (Recommended - Easiest)

#### Step 1: Download Your Code
1. In Replit, click the **three dots menu** (⋯) in the file explorer
2. Select **"Download as zip"**
3. Extract the ZIP file to your computer

#### Step 2: Create GitHub Repository
1. Go to [GitHub.com](https://github.com) and sign in (create account if needed)
2. Click **"New repository"**
3. Repository name: `shrish-group-api`
4. Make it **Public** (required for free hosting) 
5. Click **"Create repository"**

#### Step 3: Upload Code to GitHub
1. Click **"uploading an existing file"** link
2. Drag and drop ALL your files from the extracted ZIP
3. Commit message: "Initial API deployment"
4. Click **"Commit changes"**

#### Step 4: Deploy on Railway
1. Go to [Railway.app](https://railway.app)
2. Click **"Start a New Project"**
3. Choose **"Deploy from GitHub repo"**
4. Connect your GitHub account
5. Select your `shrish-group-api` repository
6. Railway will automatically detect it's a Python Flask app
7. Click **"Deploy"**

#### Step 5: Your API is Live!
- Railway will give you a URL like: `https://your-app-name.railway.app`
- Test it: `https://your-app-name.railway.app/api/health`
- Your AI endpoint: `https://your-app-name.railway.app/api/ai/query?q=need%20cab%20to%20airport`

### Option 2: Render.com (Alternative)

#### Steps 1-3: Same as Railway (Download, GitHub, Upload)

#### Step 4: Deploy on Render
1. Go to [Render.com](https://render.com)
2. Click **"New +"** → **"Web Service"**
3. Connect GitHub repository
4. Select `shrish-group-api`
5. Settings will auto-configure from `render.yaml`
6. Click **"Create Web Service"**

#### Step 5: Live API
- Render URL: `https://your-app-name.onrender.com`
- Same endpoints work immediately

## 💰 Cost Comparison

| Platform | Free Tier | Limitations |
|----------|-----------|-------------|
| **Railway** | $5/month credits | Covers most small APIs |
| **Render** | 750 hours/month | Always-on service |
| **Replit** | $25 credits with Core | $20/month subscription |

## 🔧 Files Created for Deployment

- `runtime.txt` - Python version
- `Procfile` - How to run the app
- `railway.json` - Railway configuration
- `render.yaml` - Render configuration

## ✅ Success Checklist

- [ ] Code downloaded from Replit
- [ ] GitHub repository created
- [ ] All files uploaded to GitHub
- [ ] Railway/Render account created
- [ ] Repository connected to hosting platform
- [ ] API deployed and accessible
- [ ] Test endpoints working: `/api/health`, `/api/ai/query`

## 🆘 Troubleshooting

**If deployment fails:**
1. Check that ALL files were uploaded to GitHub
2. Ensure `pyproject.toml` is included
3. Verify the app runs locally first
4. Check platform logs for specific errors

**Need help?** Share the error message and I'll help you fix it!