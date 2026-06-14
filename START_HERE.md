# 🎯 START HERE - Quick Guide

## What You Have

An **autonomous AI agent** that:
1. Clones GitHub repositories
2. Detects and fixes code issues automatically
3. Uses AI (Google Gemini) to generate fixes
4. Creates commits and pushes to new branch
5. Shows results in a beautiful dashboard

---

## ⚡ Quick Start (3 Steps)

### 1. Install

```bash
npm install
cd backend && pip install -r requirements.txt && cd ..
```

### 2. Configure

Edit `backend/.env`:
```env
GOOGLE_API_KEY=your-key-from-https://makersuite.google.com/app/apikey
```

### 3. Run

**Windows:** Double-click `START_APP.bat`

**Manual:**
```bash
# Terminal 1
cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2
npm run dev
```

**Open:** http://localhost:8081

---

## 🎮 How to Use

1. **Open** http://localhost:8081
2. **Enter:**
   - Repository: `https://github.com/username/repo`
   - Team Name: `DevTeam`
   - Leader: `Alice`
3. **Click** "Run Agent"
4. **Watch** it detect and fix issues automatically!

---

## 📊 What You'll See

```
Status:          PASSED ✅
Total Failures:  8
Total Fixes:     5
Score:           125/150
Branch Created:  DEVTEAM_ALICE_AI_Fix
```

Plus:
- Detailed fixes table
- Execution timeline
- Score breakdown

---

## 🧪 Test Repositories

Try these:

**Python with issues:**
```
https://github.com/Manish-CodeByte/Voice-Mart
```

**Node.js:**
```
https://github.com/dhanushetty05/AgriLink
```

---

## ✨ Key Features

- ✅ Detects 6+ issue types (syntax, imports, linting, etc.)
- ✅ AI-powered fix generation
- ✅ Automatic git commits
- ✅ Works with Python and Node.js
- ✅ No dummy data - real fixes only
- ✅ Beautiful modern dashboard

---

## 🐛 Common Issues

### No fixes applied?
→ Check `backend/.env` has `GOOGLE_API_KEY` set

### Backend won't start?
→ Run: `cd backend && pip install -r requirements.txt`

### Frontend won't start?
→ Run: `npm install`

### Port already in use?
→ Close other apps or change port

---

## 📚 More Help

- **README.md** - Full project overview
- **HOW_TO_RUN.md** - Detailed setup guide
- **API Docs** - http://localhost:8000/docs

---

## 🚀 You're Ready!

Your system is working and ready to heal repositories!

**Next:** Open http://localhost:8081 and test it! 🎉
