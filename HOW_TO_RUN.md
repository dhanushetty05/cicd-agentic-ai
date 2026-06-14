# 🚀 HOW TO RUN

## Prerequisites

- ✅ Python 3.12+ installed
- ✅ Node.js 20+ installed
- ✅ Git installed

Check versions:
```bash
python --version    # Should be 3.12+
node --version      # Should be 20+
npm --version       # Should be 10+
```

---

## Step-by-Step Setup

### 1. Install Dependencies

```bash
# Frontend dependencies
npm install

# Backend dependencies
cd backend
pip install -r requirements.txt
cd ..
```

### 2. Configure API Keys

Create or edit `backend/.env`:

```env
# Get from: https://makersuite.google.com/app/apikey (FREE)
GOOGLE_API_KEY=your-gemini-api-key-here

# Get from: https://github.com/settings/tokens (optional)
GITHUB_TOKEN=your-github-token-here
```

**Important:** The API key is required for AI-powered fixes!

---

## Running the Application

### Option 1: Quick Start (Windows)

```bash
# Just double-click:
START_APP.bat
```

This will:
1. Start backend on port 8000
2. Start frontend on port 8081
3. Open browser automatically

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
npm run dev
```

---

## Access the Application

Once running:

| Service | URL | Purpose |
|---------|-----|---------|
| **Dashboard** | http://localhost:8081 | Main web interface |
| **Backend API** | http://localhost:8000 | API server |
| **API Docs** | http://localhost:8000/docs | Interactive API docs |
| **Health Check** | http://localhost:8000/health | Server status |

---

## Using the Application

### 1. Open Dashboard

Navigate to: **http://localhost:8081**

### 2. Enter Repository Details

```
Repository URL: https://github.com/username/repo
Team Name:      DevTeam
Leader Name:    Alice
```

### 3. Run Agent

Click **"Run Agent"** button and watch:
- Real-time progress
- Issues being detected
- Fixes being applied
- Results with scoring

### 4. View Results

See:
- Summary (status, failures, fixes, time)
- Score (0-150 points)
- Fixes table (all applied fixes)
- Timeline (iteration-by-iteration)

---

## Test Repositories

Try these to test the system:

```bash
# Python repo with issues
https://github.com/Manish-CodeByte/Voice-Mart

# Node.js repo
https://github.com/dhanushetty05/AgriLink

# Your own repo
https://github.com/yourusername/yourrepo
```

---

## Expected Results

### Repository WITH Issues:
```
Status:          PASSED
Total Failures:  8
Total Fixes:     5
Iterations:      1-2
Time:            30-120s
Score:           110-140/150
```

### Repository WITHOUT Issues:
```
Status:          NO_ISSUES
Total Failures:  0
Total Fixes:     0
Iterations:      1
Score:           140/150
```

---

## Stopping the Application

### If using START_APP.bat:
- Close the terminal windows

### If using manual start:
- Press `Ctrl+C` in each terminal

---

## Docker (Alternative)

If you prefer Docker:

```bash
# Start all services
docker-compose up

# Access
Frontend: http://localhost:5173
Backend:  http://localhost:8000

# Stop
docker-compose down
```

---

## Troubleshooting

### Backend won't start?

**Error: ModuleNotFoundError**
```bash
cd backend
pip install -r requirements.txt
```

**Error: Port 8000 already in use**
```bash
# Find process
netstat -ano | findstr :8000

# Kill process (Windows)
taskkill /PID <PID> /F

# Kill process (Linux/Mac)
kill -9 <PID>
```

### Frontend won't start?

**Error: Cannot find module**
```bash
npm install
```

**Port 8080 in use?**
- Vite will automatically use next available port (usually 8081)

### No fixes being applied?

1. **Check API key:**
   ```bash
   cat backend/.env    # Linux/Mac
   type backend\.env   # Windows
   ```

2. **Restart backend after adding API key**

3. **Check backend logs:**
   - Should see "[PHASE X]" messages
   - Should see "Fix applied and committed"

### Can't connect to backend?

1. Check backend is running: http://localhost:8000/health
2. Check CORS settings (should allow all origins)
3. Check firewall isn't blocking port 8000

---

## Common Issues

### Issue: Google Gemini not available

**Solution:** 
```bash
# Make sure API key is set in backend/.env
GOOGLE_API_KEY=AIzaSy...
```

### Issue: Git push fails

**Solution:**
- Repository branch protection may be enabled
- Check GitHub token has push permissions
- Agent creates new branch, doesn't push to main

### Issue: Tests not found

**Solution:**
- Agent will run static analysis instead
- Will scan code for issues directly
- No tests required (but recommended)

---

## Performance Tips

1. **Use Google Gemini** (free) instead of OpenAI (paid)
2. **Close unused applications** to free memory
3. **Use smaller repos** for faster results
4. **Check internet connection** for API calls

---

## Next Steps

Once running successfully:

1. ✅ Test with sample repositories
2. ✅ Try your own repositories
3. ✅ Check results accuracy
4. ✅ Review fixes in Fixes Table
5. ✅ Deploy to production (optional)

---

## Getting Help

If you're still stuck:

1. Check **README.md** for overview
2. Check **START_HERE.md** for complete guide
3. Check backend terminal for error messages
4. Check browser console (F12) for frontend errors
5. Check API docs: http://localhost:8000/docs

---

## Verification Checklist

Before reporting issues, verify:

- [ ] Python 3.12+ installed
- [ ] Node.js 20+ installed
- [ ] Dependencies installed (`npm install` and `pip install -r requirements.txt`)
- [ ] API key set in `backend/.env`
- [ ] Backend running (check http://localhost:8000/health)
- [ ] Frontend running (check http://localhost:8081)
- [ ] No firewall blocking ports 8000 or 8081
- [ ] Internet connection working (for API calls)

---

**You're all set! Open http://localhost:8081 and start healing repositories! 🎉**
