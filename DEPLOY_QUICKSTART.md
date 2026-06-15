# 🚀 Quick Deploy Guide - 10 Minutes to Production

Deploy your AUTOFIX AI to Vercel (frontend) + Render (backend) in 3 simple steps!

---

## 🎯 What You Need

- GitHub account (to store code)
- Vercel account - [Sign up free](https://vercel.com/signup)
- Render account - [Sign up free](https://render.com/register)
- Google Gemini API key - [Get free key](https://makersuite.google.com/app/apikey)

---

## Step 1️⃣: Push Code to GitHub (if not already)

```bash
# Initialize git (if needed)
git init
git add .
git commit -m "Initial commit"

# Create GitHub repo and push
# Go to github.com/new and create a repo called "CICD-AGENTIC-AI"
git remote add origin https://github.com/YOUR_USERNAME/CICD-AGENTIC-AI.git
git branch -M main
git push -u origin main
```

---

## Step 2️⃣: Deploy Backend to Render (5 minutes)

### A. Create Web Service

1. Go to [render.com/dashboard](https://dashboard.render.com/)
2. Click **"New +"** → **"Web Service"**
3. Click **"Connect GitHub"** → Authorize Render
4. Select your repository: `CICD-AGENTIC-AI`

### B. Configure Service

Fill in these settings:

```
Name:              autofix-backend
Region:            Oregon (US West)
Branch:            main
Runtime:           Python 3
Build Command:     pip install -r backend/requirements.txt
Start Command:     cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT
```

### C. Add Environment Variables

Click **"Advanced"** → **"Add Environment Variable"**:

| Key | Value |
|-----|-------|
| `GOOGLE_API_KEY` | `your-gemini-api-key-here` |
| `PYTHON_VERSION` | `3.12.0` |
| `LOG_LEVEL` | `info` |

Optional (for private repos):
| Key | Value |
|-----|-------|
| `GITHUB_TOKEN` | `your-github-token` |

### D. Deploy!

1. Select **Free Plan** (or Starter for $7/month)
2. Click **"Create Web Service"**
3. Wait 5-10 minutes for deployment
4. ✅ Your backend URL: `https://autofix-backend-XXXX.onrender.com`

### E. Test Backend

Visit: `https://autofix-backend-XXXX.onrender.com/health`

Should see:
```json
{"status": "healthy"}
```

🎉 **Backend is live!** Copy your backend URL for Step 3.

---

## Step 3️⃣: Deploy Frontend to Vercel (3 minutes)

### A. Update Environment Variable

Before deploying, update `.env.production`:

```env
VITE_API_URL=https://autofix-backend-XXXX.onrender.com
```

Replace `XXXX` with your actual Render URL!

Commit the change:
```bash
git add .env.production
git commit -m "Add production backend URL"
git push
```

### B. Deploy to Vercel

#### Option 1: Using Vercel Dashboard (Easiest)

1. Go to [vercel.com](https://vercel.com)
2. Click **"Add New"** → **"Project"**
3. Click **"Import Git Repository"**
4. Select your `CICD-AGENTIC-AI` repo
5. Configure:
   ```
   Framework Preset:    Vite
   Root Directory:      ./
   Build Command:       npm run build
   Output Directory:    dist
   ```
6. Add Environment Variable:
   ```
   Name:  VITE_API_URL
   Value: https://autofix-backend-XXXX.onrender.com
   ```
7. Click **"Deploy"**
8. Wait 2-3 minutes

#### Option 2: Using Vercel CLI

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel

# Add environment variable
vercel env add VITE_API_URL production
# Enter: https://autofix-backend-XXXX.onrender.com

# Deploy to production
vercel --prod
```

### C. Get Your URL

✅ Your app is live at: `https://autofix-ai-XXXX.vercel.app`

---

## 🎊 That's It! Test Your App

1. **Open your Vercel URL:** `https://autofix-ai-XXXX.vercel.app`

2. **Try it with a test repo:**
   ```
   Repository URL:  https://github.com/Manish-CodeByte/Voice-Mart
   Team Name:       TestTeam
   Leader Name:     YourName
   ```

3. **Click "Run Agent"**

4. **Watch the magic happen!** 🪄

---

## 🔧 Final Step: Update Backend CORS

To allow your Vercel frontend to connect to Render backend:

1. **Edit `backend/main.py`:**

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8081",
        "http://localhost:5173",
        "https://autofix-ai-XXXX.vercel.app",  # ← Add your Vercel URL
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

2. **Commit and push:**

```bash
git add backend/main.py
git commit -m "Update CORS for production"
git push
```

Render will auto-deploy in ~5 minutes.

---

## 📊 Your Production URLs

Save these for reference:

```
Frontend:     https://autofix-ai-XXXX.vercel.app
Backend API:  https://autofix-backend-XXXX.onrender.com
API Docs:     https://autofix-backend-XXXX.onrender.com/docs
Health Check: https://autofix-backend-XXXX.onrender.com/health
```

---

## 🚨 Troubleshooting

### Backend returns 502 Bad Gateway?

**Cause:** Free tier spun down (cold start)  
**Solution:** Wait 30-60 seconds, then retry. First request wakes up the server.

### Frontend can't connect to backend?

**Cause:** CORS not updated  
**Solution:**
1. Add Vercel URL to `allow_origins` in `backend/main.py`
2. Push changes to trigger Render redeployment

### Environment variables not working?

**Solution:**
- **Render:** Dashboard → Service → Environment → Add variables
- **Vercel:** Dashboard → Project → Settings → Environment Variables → Add

### Build fails?

**Solution:**
```bash
# Test locally first
npm run build

# If errors, fix them, then:
git add .
git commit -m "Fix build errors"
git push
```

---

## 💰 Cost

### Free Tier (Perfect for testing/demos)
- **Render:** Free (750 hrs/month, spins down after 15 min)
- **Vercel:** Free (100 GB bandwidth)
- **Total:** $0/month

### Production (Recommended for real use)
- **Render Starter:** $7/month (no spin-down, better performance)
- **Vercel Pro:** $20/month (more bandwidth, team features)
- **Total:** $27/month

Start with free, upgrade when needed! 🎯

---

## 🔄 Auto-Deploy Setup

Both platforms auto-deploy on git push:

```bash
# Make changes
git add .
git commit -m "New feature"
git push

# Vercel builds in ~2 min
# Render builds in ~5 min
# Both deploy automatically! 🚀
```

---

## 📚 Next Steps

✅ Share your app URL with others  
✅ Set up custom domain (optional)  
✅ Monitor usage in dashboards  
✅ Add more features  
✅ Scale when needed  

For detailed guides, see:
- `DEPLOYMENT_GUIDE.md` - Complete deployment documentation
- `README.md` - Project overview
- `HOW_TO_RUN.md` - Local development setup

---

## 🎉 Congratulations!

Your AUTOFIX AI is now live and accessible worldwide! 🌍

**Frontend:** https://autofix-ai-XXXX.vercel.app  
**Backend:** https://autofix-backend-XXXX.onrender.com

Share it, test it, improve it! 🚀

---

## 💡 Pro Tips

1. **Prevent Cold Starts:** Use [UptimeRobot](https://uptimerobot.com) to ping backend every 5 min
2. **Custom Domain:** Add via Vercel dashboard (Settings → Domains)
3. **Monitor Logs:**
   - Render: Dashboard → Service → Logs
   - Vercel: Dashboard → Deployments → View logs
4. **Upgrade When Ready:** Switch to paid plans for better performance

---

Need help? Check the full `DEPLOYMENT_GUIDE.md`! 📖
