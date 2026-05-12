# 🧠 Cognitive Guardian AI
### An AI that makes you think — not lazy.

Powered by **Groq (LLaMA 3)** · Built with **Streamlit**

---

## 📂 Project Structure

```
cognitive_guardian/
├── .streamlit/
│   └── secrets.toml        ← 🔒 Your API Key goes here
├── assets/
│   └── chatgpt.css         ← Dark theme UI
├── logic/
│   ├── __init__.py
│   └── guardian_brain.py   ← AI brain + Groq connection
├── app.py                  ← Main Streamlit app
├── requirements.txt
└── README.md
```

---

## 🚀 Setup Guide (Step by Step)

### Step 1 — Get Your Free Groq API Key
1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up (free, takes 30 seconds)
3. Click **"Create API Key"**
4. Copy the key (starts with `gsk_...`)

### Step 2 — Paste Your API Key
Open the file `.streamlit/secrets.toml` and replace the placeholder:

```toml
GROQ_API_KEY = "gsk_PASTE_YOUR_ACTUAL_KEY_HERE"
```

> ⚠️ **Never share this key or push it to GitHub!**

### Step 3 — Install Dependencies
Open a terminal inside the `cognitive_guardian` folder and run:

```bash
pip install -r requirements.txt
```

### Step 4 — Run the App

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`

---

## 🎮 How to Use (Demo Flow)

1. **Onboarding Popup** appears — enter your Name, Role, and Learning Style
2. **Chat screen** loads with a personalised greeting
3. Ask any question — e.g. *"What is Pythagoras theorem?"*
4. The Guardian will **guide you first**, then **reveal the answer**

---

## 👤 Profiles Supported

| Role              | Behaviour                                      |
|-------------------|------------------------------------------------|
| Child (Explorer)  | Emojis, fun analogies, Minecraft/Pizza/Lego    |
| Student           | Socratic, encouraging, step-by-step examples   |
| Developer         | Concise, technical, code blocks                |
| Professional      | Clear, structured, real-world examples         |
| Curious Learner   | Balanced, friendly, open-ended exploration     |

---

## 🛠️ Troubleshooting

| Problem                        | Fix                                                  |
|--------------------------------|------------------------------------------------------|
| `ModuleNotFoundError`          | Run `pip install -r requirements.txt`                |
| API Key error                  | Check `.streamlit/secrets.toml` — no spaces/quotes   |
| App doesn't open in browser    | Go to `http://localhost:8501` manually               |
| Blank/white screen             | Check terminal for errors, restart with `streamlit run app.py` |

---

## 📦 Tech Stack

- **Frontend + Backend**: Streamlit (Python)
- **AI Model**: LLaMA 3 8B via Groq API
- **Theme**: Custom ChatGPT Dark Mode CSS
- **Pedagogy**: Two-Step Teaching Model (Scaffold → Reveal)

---

*"An AI that makes humans smarter, not lazier."*
