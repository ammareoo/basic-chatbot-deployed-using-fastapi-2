<div align="center">

# 🤖 AI Chatbot

**A production-ready conversational AI chatbot — fully deployable on Vercel for free.**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-F55036?style=flat-square)](https://console.groq.com)
[![Vercel](https://img.shields.io/badge/Deployed_on-Vercel-000000?style=flat-square&logo=vercel&logoColor=white)](https://vercel.com)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)
[![Free](https://img.shields.io/badge/Cost-100%25_Free-6366f1?style=flat-square)](#)

[**Live Demo**](https://your-project.vercel.app) · [**Report Bug**](https://github.com/YOUR_USERNAME/chatbot/issues) · [**Request Feature**](https://github.com/YOUR_USERNAME/chatbot/issues)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running Locally](#running-locally)
- [Deployment](#-deployment)
  - [Deploy on Vercel](#deploy-on-vercel)
- [API Reference](#-api-reference)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

AI Chatbot is a full-stack conversational AI application powered by **Groq's LLaMA 3.3 70B** model. It features a clean, responsive HTML/CSS/JS frontend and a stateless **FastAPI** backend — both deployed together on a single **Vercel** URL at zero cost.

Unlike traditional setups that require separate hosting for a Python frontend (e.g. Streamlit), this project replaces the Python frontend with pure HTML/CSS/JS, making the entire application fully compatible with Vercel's serverless infrastructure.

> **Multi-user ready** — each user's conversation is isolated in their own browser session. No shared state, no data leakage between users.

---

## ✨ Features

- 💬 **Real-time AI chat** powered by Groq LLaMA 3.3 70B (fastest open-source LLM)
- 👥 **Multi-user support** — each browser session is fully independent
- 🎨 **Modern UI** — dark theme, animated typing indicator, chat bubbles, auto-scroll
- ⌨️ **Keyboard shortcuts** — Enter to send, Shift+Enter for new line
- 🔄 **Conversation history** — full context sent with every message (up to 20 turns)
- 📱 **Responsive design** — works on desktop and mobile
- ⚡ **Stateless backend** — scales effortlessly, no server-side session storage
- 🆓 **Completely free** — Groq free tier + Vercel free tier
- 🔒 **Secure** — API key never exposed to the frontend

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **AI Model** | Groq LLaMA 3.3 70B | Language model inference |
| **Backend** | FastAPI (Python) | REST API, request handling |
| **Frontend** | HTML + CSS + JavaScript | Chat UI |
| **Deployment** | Vercel | Hosting (serverless) |
| **Validation** | Pydantic v2 | Request/response schemas |

---

## 🏗 Architecture

```
Browser (index.html)
      │
      │  POST /chat  { message, history[] }
      │  GET  /health
      ▼
Vercel Serverless Function
(api/index.py — FastAPI)
      │
      │  chat.completions.create()
      ▼
Groq API — LLaMA 3.3 70B
```

**How multi-user isolation works:**

Each user's browser keeps its own `history` array in JavaScript memory (`let history = []`). On every message, the frontend sends the **full conversation history** to the backend. The backend is completely stateless — it receives history, calls Groq, and returns the reply. No user data is stored on the server.

```
User A browser: [msg1, msg2, msg3] ──► /chat ──► Groq ──► reply
User B browser: [msg1]             ──► /chat ──► Groq ──► reply
                 ↑
          Completely separate — never mixed
```

---

## 📁 Project Structure

```
chatbot/
│
├── api/
│   └── index.py          # FastAPI backend — handles /chat and /health
│
├── index.html            # Complete frontend — HTML, CSS, and JavaScript
│
├── vercel.json           # Vercel routing config
│                         #   /health → api/index.py
│                         #   /chat   → api/index.py
│                         #   /*      → index.html
│
├── requirements.txt      # Python dependencies
│
├── .env                  # Local secrets (never committed to git)
├── .gitignore            # Excludes .env, __pycache__, logs
├── run.cmd               # Windows: double-click to run locally
└── README.md             # You are here
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+** — [download here](https://python.org/downloads) or use Anaconda
- **Groq API Key** (free) — [get one here](https://console.groq.com/keys)
- **Git** — [download here](https://git-scm.com)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/chatbot.git
cd chatbot
```

**2. Install Python dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure your API key**

Open `.env` and replace the placeholder:
```env
GROQ_API_KEY=gsk_your_actual_key_here
```

Get your free key at **https://console.groq.com/keys** — no credit card required.

### Running Locally

**Option A — Double-click (Windows, easiest)**
```
Double-click run.cmd
```
It installs dependencies, checks your `.env`, and starts the server automatically.

**Option B — Terminal (Cursor / VS Code)**

Open a terminal in the project folder and run:
```bash
python api/index.py
```

Then open **http://localhost:8000** in your browser.

You should see:
```
🚀 Starting chatbot at http://localhost:8000
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Verify it's working:**
- Frontend → http://localhost:8000
- Health check → http://localhost:8000/health → `{"status":"healthy"}`
- API docs → http://localhost:8000/docs (auto-generated by FastAPI)

---

## ☁️ Deployment

### Deploy on Vercel

The entire application — frontend and backend — deploys to a **single Vercel URL** for free.

#### Step 1 — Push to GitHub

```bash
git init
git add .
git commit -m "feat: initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/chatbot.git
git push -u origin main
```

> ⚠️ Make sure `.env` is in your `.gitignore` before pushing. Your API key must **never** be committed to GitHub.

#### Step 2 — Import to Vercel

1. Go to **[vercel.com](https://vercel.com)** → sign in with GitHub
2. Click **"Add New Project"**
3. Select your `chatbot` repository → click **"Import"**
4. Leave all settings as default
5. Click **"Deploy"**

Vercel detects `vercel.json` automatically and configures routing.

#### Step 3 — Add your API key

1. In your Vercel project → **Settings** tab → **Environment Variables**
2. Click **"Add New"**:

| Key | Value |
|-----|-------|
| `GROQ_API_KEY` | `gsk_your_actual_key_here` |

3. Click **Save**

#### Step 4 — Redeploy

1. Go to the **Deployments** tab
2. Click **`...`** next to the latest deployment → **"Redeploy"**
3. Wait ~60 seconds

#### Step 5 — Done ✅

Your chatbot is live at:
```
https://your-project.vercel.app
```

Test it:
```
https://your-project.vercel.app/health
→ {"status":"healthy","model":"llama-3.3-70b-versatile"}
```

> **Note:** Vercel free tier serverless functions may have a cold start of ~1-2 seconds on the first request after inactivity. This is normal.

---

## 📡 API Reference

### `GET /health`
Returns backend status and active model.

**Response:**
```json
{
  "status": "healthy",
  "model": "llama-3.3-70b-versatile"
}
```

---

### `POST /chat`
Send a message and receive an AI reply.

**Request body:**
```json
{
  "message": "What is the capital of France?",
  "history": [
    { "role": "user",      "content": "Hello!" },
    { "role": "assistant", "content": "Hi! How can I help you today?" }
  ]
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `message` | `string` | ✅ | The user's current message (1–4000 chars) |
| `history` | `array` | ❌ | Previous messages for context (last 20 used) |

**Response:**
```json
{
  "reply": "The capital of France is Paris."
}
```

**Error responses:**

| Status | Meaning |
|--------|---------|
| `500` | `GROQ_API_KEY` not set in environment |
| `502` | Groq API returned an error |
| `422` | Invalid request body |

---

## ⚙️ Configuration

All configuration is done via environment variables.

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `GROQ_API_KEY` | ✅ Yes | — | Your Groq API key. Get free at [console.groq.com/keys](https://console.groq.com/keys) |
| `GROQ_MODEL` | ❌ No | `llama-3.3-70b-versatile` | Groq model to use |
| `PORT` | ❌ No | `8000` | Port for local development |

**Available Groq models:**

| Model | Speed | Quality |
|-------|-------|---------|
| `llama-3.3-70b-versatile` | Fast | ⭐⭐⭐⭐⭐ (default) |
| `llama-3.1-8b-instant` | Fastest | ⭐⭐⭐ |
| `mixtral-8x7b-32768` | Medium | ⭐⭐⭐⭐ |

---

## 🔧 Troubleshooting

| Problem | Likely Cause | Fix |
|---------|-------------|-----|
| `GROQ_API_KEY not set` | Missing env var | Add key to `.env` (local) or Vercel environment variables (deployed) |
| `pip not found` | Python not on PATH | Run `C:\Users\YOUR_NAME\anaconda3\python.exe -m pip install -r requirements.txt` |
| `Cannot reach the server` | Backend not running | Run `python api/index.py` and check terminal for errors |
| Vercel shows 500 error | Missing API key | Go to Vercel → Settings → Environment Variables → add `GROQ_API_KEY` → Redeploy |
| `Port 8000 already in use` | Another process running | Run `netstat -ano \| findstr :8000` then `taskkill /PID <pid> /F` |
| Changes not live on Vercel | Not pushed to GitHub | Run `git add . && git commit -m "update" && git push` |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'feat: add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">

Built with ❤️ using **FastAPI** · **Groq** · **Vercel**

</div>