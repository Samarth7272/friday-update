<<<<<<< HEAD
# Friday Update

A small FastAPI service that turns a week's worth of task updates or commit
messages into a short, professional client-update email, using a free LLM
API (Groq or Gemini). Includes a full custom frontend — no Swagger-only demo.

```
friday-update/
├── main.py              # FastAPI app: /health, /friday-update, serves static/
├── static/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── requirements.txt
├── .env.example
├── .gitignore
└── Procfile             # for Railway / Render
```

## 1. Run it locally

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# open .env and paste in ONE api key (Groq or Gemini) — see step 2

uvicorn main:app --reload
```

Open **http://127.0.0.1:8000** — that's the full UI. `/docs` still gives you
Swagger if you want to hit the endpoint directly.

## 2. Get a free API key

**Groq (default, fast)** — console.groq.com/keys → create a key → paste into
`GROQ_API_KEY` in `.env`. Leave `LLM_PROVIDER=groq`.

**Gemini (alternative)** — aistudio.google.com/apikey → create a key → paste
into `GEMINI_API_KEY` and set `LLM_PROVIDER=gemini` in `.env`.

Model names on both platforms get renamed/retired fairly often. If a request
fails with a model-not-found error, check the current list:
[Groq models](https://console.groq.com/docs/models) ·
[Gemini models](https://ai.google.dev/gemini-api/docs/models) — then update
`GROQ_MODEL` / `GEMINI_MODEL` in `.env` to match.

## 3. Try the endpoint directly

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

## 4. Deploy it live

**Render**
1. Push this folder to a GitHub repo.
2. New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add `LLM_PROVIDER` and your `GROQ_API_KEY` (or `GEMINI_API_KEY`) under
   Environment.

**Railway**
1. Push this folder to a GitHub repo.
2. New Project → Deploy from GitHub repo. Railway detects Python and uses
   the `Procfile` automatically.
3. Add the same environment variables under Variables.
4. Generate a public domain under Settings → Networking.

Either way, once deployed, the same UI is live at your public URL — nothing
to configure on the frontend, it calls its own origin.

## Notes for your submission

The task asked you to disclose what you used and how. Some honest starting
points to personalize — swap in what you actually did once you've run and
tested it yourself, rather than copying these as-is:

- What AI helped with: scaffolding the FastAPI backend, the Groq/Gemini
  integration, and the frontend (HTML/CSS/JS).
- What you should still do before submitting: run it locally, confirm the
  generated emails actually read well, test the add/remove update rows on
  a phone screen, and deploy it to see it live end to end.
- A genuine "what I'd improve with more time" only works if it's based on
  problems you actually hit — so this is worth writing after you've used it,
  not before.
=======
# friday-update
FastAPI application that generates professional client Friday update emails using the Groq LLM API.
>>>>>>> cb37fc61d2bd69bfd383a22d90acffe6efcd1c88
