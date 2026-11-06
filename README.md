<div align="center">

# ✉️ Friday Update Generator

### AI-Powered Client Update Emails in One Click

*A FastAPI service that turns a week's worth of task updates or commit messages into a short, professional client-update email using a free LLM API (Groq or Gemini), with a custom frontend included.*



![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)




![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)




![Groq](https://img.shields.io/badge/Groq-LLM%20API-F55036)




![Gemini](https://img.shields.io/badge/Gemini-LLM%20API-4285F4?logo=googlegemini&logoColor=white)




![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?logo=javascript&logoColor=black)




![HTML5](https://img.shields.io/badge/HTML5-CSS3-E34F26?logo=html5&logoColor=white)



[📧 Hire Me](mailto:samarthworldwide@gmail.com) · [💼 LinkedIn](https://www.linkedin.com/in/samarth-shukla-b72003293) · [🐙 GitHub](https://github.com/Samarth7272)

</div>

---

## 📌 TL;DR (for recruiters)

- **What:** A REST API plus web UI that converts a list of weekly updates into a polished client email.
- **Why it matters:** Shows I can integrate LLM APIs into a real product, design a clean API with FastAPI and ship a working frontend.
- **Provider-agnostic:** Switch between **Groq** and **Gemini** by changing one environment variable.
- **Stack:** Python · FastAPI · Groq / Gemini LLM APIs · HTML · CSS · JavaScript

---

## 🎯 The Problem

Every week, developers and freelancers spend time turning scattered notes and commit messages into a clear, professional status email for clients. It is repetitive, and the tone is easy to get wrong.

**Friday Update Generator** automates this. Enter your updates, the project name, the client name and your name, and get a ready-to-send email.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 **LLM-generated emails** | Turns raw updates into a short, professional client email |
| 🔀 **Switchable LLM provider** | Use Groq (fast, default) or Gemini with a single `LLM_PROVIDER` setting |
| 🌐 **Custom frontend** | Full HTML/CSS/JS interface, not just a Swagger demo |
| ➕ **Dynamic update rows** | Add and remove update entries in the UI |
| 📄 **Auto API docs** | Interactive Swagger UI available at `/docs` |
| ❤️ **Health endpoint** | `/health` for uptime checks |
| 🔒 **Secrets via `.env`** | API keys are kept out of source code |
| 🚀 **Deploy-ready** | Includes a `Procfile` for Railway and Render |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core language |
| **FastAPI** | REST API framework |
| **Uvicorn** | ASGI server |
| **Groq API / Gemini API** | LLM email generation |
| **HTML, CSS, JavaScript** | Custom frontend |
| **Git & GitHub** | Version control |

---

## 🏗️ Architecture

```
        USER (browser UI)
               │
               ▼
     static/  (index.html · style.css · script.js)
               │   POST /friday-update (JSON)
               ▼
        FastAPI  (main.py)
               │
               ▼
     LLM provider (Groq or Gemini)
               │
               ▼
     Professional client email
```

---

## 🔌 API Overview

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `POST` | `/friday-update` | Generate a client update email |
| `GET` | `/docs` | Interactive Swagger documentation |

**Example request**

```bash
curl -X POST http://127.0.0.1:8000/friday-update \
  -H "Content-Type: application/json" \
  -d '{
    "updates": ["Fixed auth bug in checkout", "Added payments unit tests"],
    "project_name": "Client Portal",
    "client_name": "Alex",
    "sender_name": "Samarth"
  }'
```

---

## 📁 Project Structure

```
friday-update/
├── main.py            # FastAPI app: API routes and LLM integration
├── static/
│   ├── index.html     # Frontend UI
│   ├── style.css      # Styling
│   └── script.js      # Frontend logic
├── requirements.txt   # Dependencies
├── .env.example       # Environment variable template
├── .gitignore
├── Procfile           # For Railway / Render
└── README.md
```

---

## 🚀 Getting Started

### 1. Run it locally

```bash
git clone https://github.com/Samarth7272/friday-update.git
cd friday-update

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env          # then add your API key (see step 2)
uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** for the full UI. Visit `/docs` for Swagger.

### 2. Get a free API key

**Groq (default, fast):** create a key at [console.groq.com/keys](https://console.groq.com/keys) and set it in `.env`:

```env
LLM_PROVIDER=groq
GROQ_API_KEY=your_key_here
```

**Gemini (alternative):** create a key at [aistudio.google.com/apikey](https://aistudio.google.com/apikey) and set:

```env
LLM_PROVIDER=gemini
GEMINI_API_KEY=your_key_here
```

> ⚠️ Model names change often on both platforms. If a request fails with a model-not-found error, check the current model list and update `GROQ_MODEL` / `GEMINI_MODEL` in `.env`.

> 🔒 Never commit your `.env` file. Only `.env.example` belongs in the repository.

---

## ☁️ Deployment

**Render**

1. Push the project to GitHub.
2. New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add `LLM_PROVIDER` and your API key under Environment.

**Railway**

1. Push the project to GitHub.
2. New Project → Deploy from GitHub repo. Railway detects Python and uses the `Procfile`.
3. Add the same environment variables under Variables.
4. Generate a public domain under Settings → Networking.

Once deployed, the same UI is live at your public URL, and the frontend calls its own origin, so nothing extra needs configuring.

---

## 🎓 Skills Demonstrated

- Building and documenting a **REST API with FastAPI**
- Integrating **LLM APIs** (Groq and Gemini) behind a provider switch
- **Prompt design** for consistent, professional output
- Writing a **vanilla JavaScript frontend** that talks to the API
- **Environment-based configuration** and secret management
- **Deployment** to Render and Railway with a Procfile
- Professional **Git/GitHub** workflow

---

## 🔮 Roadmap

- [ ] 🧪 Automated tests (pytest) with the LLM call mocked
- [ ] ✅ Request validation and clearer error messages
- [ ] 🎭 Tone options (formal, friendly, concise)
- [ ] 📥 Import commits directly from a GitHub repository
- [ ] 📤 Send the email directly via SMTP
- [ ] 🐳 Docker setup and GitHub Actions CI

---

## 👨‍💻 About the Author

**Samarth Shukla** is a final-year B.Tech Computer Science student and Software Engineer Intern at LV8 Tech, working on REST API design, OAuth 2.0 and backend architecture for fintech integrations (Next.js, TypeScript, PostgreSQL).

**Skills:** JavaScript/TypeScript · React/Next.js · Node.js/Express · Python (FastAPI, Flask) · MongoDB · PostgreSQL · SQL · Docker · AWS · Git

### 💼 Open to Opportunities

I'm actively looking for **Software Engineer, Backend and Full-Stack** roles (full-time and internships). If this project caught your eye, I'd love to talk.

[

![Email](https://img.shields.io/badge/Email-samarthworldwide%40gmail.com-D14836?logo=gmail&logoColor=white)

](mailto:samarthworldwide@gmail.com)
[

![LinkedIn](https://img.shields.io/badge/LinkedIn-Samarth%20Shukla-0A66C2?logo=linkedin&logoColor=white)

](https://www.linkedin.com/in/samarth-shukla-b72003293)
[

![GitHub](https://img.shields.io/badge/GitHub-Samarth7272-181717?logo=github&logoColor=white)

](https://github.com/Samarth7272)

---

<div align="center">

⭐ If you found this project useful, please give it a star!

</div>
