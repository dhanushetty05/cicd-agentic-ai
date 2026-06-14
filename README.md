# 🤖 AUTOFIX AI - Autonomous CI/CD Healing Agent

> **Production-ready AI agent that automatically detects and fixes code issues in GitHub repositories.**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.3-61DAFB?logo=react)](https://react.dev/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python)](https://www.python.org/)

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Frontend
npm install

# Backend
cd backend
pip install -r requirements.txt
cd ..
```

### 2. Configure API Keys

Edit `backend/.env`:

```env
# Google Gemini (FREE) - Get from https://makersuite.google.com/app/apikey
GOOGLE_API_KEY=your-gemini-api-key

# GitHub Token (for private repos) - Get from https://github.com/settings/tokens
GITHUB_TOKEN=your-github-token
```

### 3. Start the Application

**Windows:**
```bash
# Double-click this file:
START_APP.bat
```

**Manual (all platforms):**
```bash
# Terminal 1 - Backend
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend
npm run dev
```

### 4. Open Dashboard

```
Frontend:  http://localhost:8081
API Docs:  http://localhost:8000/docs
```

---

## ✨ Features

- ✅ **Autonomous Healing** - Clones, analyzes, fixes, and commits automatically
- ✅ **Multi-Language Support** - Python (pytest, flake8) and Node.js (Jest, ESLint)
- ✅ **AI-Powered Fixes** - Uses Google Gemini or OpenAI to generate intelligent fixes
- ✅ **6+ Issue Types** - Detects syntax, imports, linting, logic, type errors, and more
- ✅ **Smart Branching** - Creates branch: `TEAMNAME_LEADERNAME_AI_Fix`
- ✅ **Real Results** - No dummy data, actual issue detection and fixing
- ✅ **Modern Dashboard** - Beautiful React UI with real-time results
- ✅ **Dynamic Scoring** - Performance score from 0-150 points

---

## 🎯 How It Works

### 1. **Input**
```
Repository URL: https://github.com/username/repo
Team Name: DevTeam
Leader Name: Alice
```

### 2. **Agent Pipeline**
```
Clone Repo → Detect Tech Stack → Install Dependencies → 
Find Tests → Run Tests → Analyze Failures → 
Generate AI Fixes → Apply Fixes → Create Commits → 
Push to Branch → Re-run Tests → Calculate Score
```

### 3. **Output**
```json
{
  "ci_status": "PASSED",
  "total_failures": 8,
  "total_fixes": 5,
  "iterations_used": 2,
  "score": 125,
  "branch_name": "DEVTEAM_ALICE_AI_Fix"
}
```

---

## 📊 Issue Detection

### Python:
- 🐛 Debug `print()` statements
- 🐛 Bare `except:` clauses
- 🐛 Missing return statements
- 🐛 Unused imports
- 🐛 Flake8 linting errors
- 🐛 Syntax errors

### JavaScript/Node.js:
- 🐛 Debug `console.log()` statements
- 🐛 `var` usage (should be `let`/`const`)
- 🐛 `==` usage (should be `===`)
- 🐛 ESLint errors
- 🐛 Import/require errors

---

## 🛠️ Tech Stack

### Frontend
- React 18.3 + TypeScript
- Vite (build tool)
- TailwindCSS + shadcn/ui
- Recharts (data visualization)
- Axios (API client)

### Backend
- Python 3.12
- FastAPI 0.115
- Google Gemini AI / OpenAI GPT
- GitPython (Git automation)
- pytest, flake8 (testing/linting)

---

## 📁 Project Structure

```
.
├── backend/
│   ├── agents/          # Multi-agent system
│   │   ├── controller.py         # Main orchestrator
│   │   ├── analyzer_agent.py     # Log analyzer
│   │   ├── classifier_agent.py   # Bug classifier
│   │   ├── fix_generator_agent.py # AI fix generator
│   │   ├── executor_agent.py     # Test executor
│   │   ├── commit_agent.py       # Git operations
│   │   └── ci_tracker_agent.py   # Iteration tracker
│   ├── utils/           # Helper functions
│   │   ├── git_helper.py         # Git operations
│   │   ├── project_detector.py   # Tech stack detection
│   │   └── scoring.py            # Score calculator
│   ├── main.py          # FastAPI entry point
│   ├── requirements.txt # Python dependencies
│   └── .env             # API keys (not in git)
│
├── src/
│   ├── components/      # React components
│   │   ├── Header.tsx
│   │   ├── InputSection.tsx
│   │   ├── RunSummaryCard.tsx
│   │   ├── ScorePanel.tsx
│   │   ├── FixesTable.tsx
│   │   └── CICDTimeline.tsx
│   ├── pages/
│   │   └── Index.tsx    # Main dashboard
│   ├── context/
│   │   └── AgentContext.tsx # State management
│   └── types/
│       └── agent.ts     # TypeScript types
│
├── START_APP.bat        # Windows quick start
├── START_HERE.md        # Complete guide
├── HOW_TO_RUN.md        # Setup instructions
├── package.json         # Node dependencies
└── docker-compose.yml   # Docker setup
```

---

## 🎨 Dashboard

### Home Page
- Modern gradient design
- Input form for repository details
- Real-time execution with loading states

### Results Display
1. **Summary Card** - Status, failures, fixes, time
2. **Score Panel** - 0-150 points with breakdown
3. **Fixes Table** - Detailed list of all fixes applied
4. **Timeline** - Iteration-by-iteration execution log

---

## 🧪 Testing

Try these test repositories:

```bash
# Python repo with issues
https://github.com/Manish-CodeByte/Voice-Mart

# Node.js repo
https://github.com/dhanushetty05/AgriLink
```

---

## 📖 Documentation

| File | Description |
|------|-------------|
| **START_HERE.md** | Complete usage guide |
| **HOW_TO_RUN.md** | Detailed setup instructions |
| **README.md** | This file |

---

## 🔧 Configuration

### Environment Variables

**Backend** (`backend/.env`):
```env
GOOGLE_API_KEY=your-key      # Google Gemini (recommended)
OPENAI_API_KEY=your-key      # OpenAI GPT-4 (optional)
GITHUB_TOKEN=your-token      # For private repos (optional)
```

### Scoring System

```
Base Score:         100 points
Speed Bonus:        0-20 points (< 2 min = +20)
Efficiency Bonus:   0-10 points (≤ 5 fixes = +10)
Quality Bonus:      0-10 points (100% success = +10)
Efficiency Penalty: -2 per fix over 15
────────────────────────────────
Final Score:        0-150 points
```

---

## 🐛 Troubleshooting

### Backend won't start?
```bash
cd backend
pip install -r requirements.txt
```

### Frontend won't start?
```bash
npm install
```

### No fixes being applied?
1. Check `backend/.env` has `GOOGLE_API_KEY`
2. Restart backend after setting API key
3. Check backend logs for errors

### Port already in use?
```bash
# Find process on port 8000
netstat -ano | findstr :8000
# Kill it
taskkill /PID <PID> /F
```

---

## 🚀 Deployment

### Docker (Recommended)

```bash
# Build and start all services
docker-compose up

# Access
Frontend: http://localhost:5173
Backend:  http://localhost:8000
```

### Manual Deployment

**Backend (Railway/Render/AWS):**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

**Frontend (Vercel/Netlify):**
```bash
npm run build
# Deploy the 'dist' folder
```

---

## 🎯 API Endpoints

### POST /run-agent
Execute the autonomous healing pipeline.

**Request:**
```json
{
  "repo_url": "https://github.com/owner/repo",
  "team_name": "DevTeam",
  "leader_name": "Alice"
}
```

**Response:**
```json
{
  "ci_status": "PASSED",
  "total_failures": 5,
  "total_fixes": 4,
  "iterations_used": 2,
  "time_taken": "2m 34s",
  "score": {
    "final_score": 125
  },
  "fixes": [...],
  "timeline": [...]
}
```

### GET /health
Health check endpoint.

### GET /docs
Interactive API documentation (Swagger UI).

---

## ⚠️ Known Limitations

- GitHub repositories only
- Max 5 retry iterations
- Best results with pytest (Python) or Jest (Node.js)
- Large repos (>1GB) may timeout
- Requires OpenAI or Google Gemini API key for AI fixes

---

## 📄 License

MIT License - Free to use for personal and commercial projects.

---

## 🙏 Credits

Built with:
- **FastAPI** - Modern Python API framework
- **React** - UI library
- **Google Gemini** - AI code generation
- **shadcn/ui** - Beautiful components
- **GitPython** - Git automation

---

## 🎉 Get Started

```bash
# 1. Install
npm install
cd backend && pip install -r requirements.txt

# 2. Configure
# Add API keys to backend/.env

# 3. Run
# Double-click START_APP.bat (Windows)
# Or run manually (see Quick Start above)

# 4. Open
http://localhost:8081
```

**Happy healing! 🚀**
