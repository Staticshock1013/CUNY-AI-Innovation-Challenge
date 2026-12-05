# CUNY ClubHub — Deployment Guide

Personal fork for competition deployment:

- Fork: https://github.com/Staticshock1013/CUNY-AI-Innovation-Challenge
- Deployment branch: `refinement/final-submission`
- Upstream (team): https://github.com/jamar712/cuny-ai-innovation-challenge

Never push to the team's `main` from this fork workflow.

## Hosting choice

| Platform | Free option | Persistent SQLite | Sleeps when idle | Notes |
|----------|-------------|-------------------|------------------|-------|
| **Railway (preferred)** | Free trial $5 once + Free plan $5/month credits | Yes (0.5 GB volume on Free/Trial) | Free plan sleeps after idle; Trial stays awake | Docker + volume for `/data` |
| Render (fallback) | Free web service | **No** persistent disk on Free | Sleeps after 15 min | Paid plan required for disks |
| Cloudflare Tunnel | Free | Uses local Mac disk | Depends on Mac staying online | Backup only |

**Do not activate paid Railway/Render subscriptions without explicit approval.**

## Architecture on Railway

```
GitHub fork (refinement/final-submission)
        │
        ▼
 Railway build (Dockerfile)
  - Python 3.12
  - apt install tesseract-ocr
  - pip install -r requirements.txt
        │
        ▼
 Waitress on 0.0.0.0:$PORT
  - APP_ENV=production
  - DATABASE_URL=sqlite:////data/clubhub.sqlite3  (volume)
  - UPLOAD_FOLDER=/data/uploads                   (volume)
  - SMS_PROVIDER=simulated
  - SHOW_DEMO_CREDENTIALS=false
  - /healthz health check
```

## Required environment variables

| Variable | Required | Notes |
|----------|----------|-------|
| `SECRET_KEY` | **Yes** | Random string; app refuses the development default in production |
| `APP_ENV` | Yes | `production` |
| `DATABASE_URL` | Yes | `sqlite:////data/clubhub.sqlite3` with a mounted volume |
| `UPLOAD_FOLDER` | Yes | `/data/uploads` on the same volume |
| `SMS_PROVIDER` | Yes | Keep `simulated` for the public demo |
| `TRUST_PROXY` | Recommended | `true` behind Railway/Render HTTPS |
| `SHOW_DEMO_CREDENTIALS` | Recommended | `false` so passwords are not on the login page |
| `DEMO_OFFICER_PASSWORD` | Recommended | Override seeded officer password |
| `DEMO_MEMBER_PASSWORD` | Recommended | Override seeded member password |
| `AUTO_SEED` | Optional | Default `true`; idempotent if users already exist |
| `TESSERACT_CMD` | Optional | Dockerfile sets `/usr/bin/tesseract` |

Never commit `.env`, secrets, or production databases.

## Railway deploy steps (first time)

1. Sign in: `railway login` (or the Railway dashboard with GitHub).
2. Create a project linked to the **personal fork**, branch `refinement/final-submission`.
3. Attach a **volume** mounted at `/data` (0.5 GB Free/Trial is enough for SQLite + flyers).
4. Set the environment variables above. Generate a unique `SECRET_KEY`.
5. Set demo passwords privately (share with judges out-of-band, not in the README for production).
6. Deploy. Confirm `https://<service>.up.railway.app/healthz` returns `"status":"ok"`.
7. Enable automatic redeploys from `refinement/final-submission` only.

Estimated cost on Free/Trial: **$0** while within included credits. Stop the service after the competition if credits are low.

## Local startup (macOS / Linux / Windows)

Requires **Python 3.11+** (3.12 recommended).

```bash
# macOS / Linux
./run.sh

# Windows
.\run.ps1
```

The launchers now:

1. Refuse Python &lt; 3.11 before creating a venv.
2. Install dependencies before launching Waitress.
3. Warn clearly if Tesseract is missing.

## Health check

`GET /healthz` → JSON:

```json
{"status":"ok","database":"ok","ocr":true,"scheme":"https"}
```

## Security checklist for public demo

- [x] Passwords hashed (Werkzeug)
- [x] CSRF on state-changing forms
- [x] Secure cookies when `SESSION_COOKIE_SECURE=true`
- [x] Login / registration rate limiting (in-process)
- [x] Upload MIME + size validation (10 MB)
- [x] SMS forced to simulated provider in production image
- [x] Demo password display gated by `SHOW_DEMO_CREDENTIALS`
- [x] Production refuses missing / development `SECRET_KEY`
- [ ] Officers should change demo passwords via env before sharing the URL widely

## Rollback

1. **Railway:** Deployments → select previous successful deployment → Redeploy.
2. **Git:** `git revert` the bad commit on `refinement/final-submission` and push (auto-redeploy).
3. **Volume data:** SQLite on `/data` survives redeploys; only wipe the volume if you intentionally reset the demo.

## Cursor Cloud Agents (iPhone)

1. Open the Cursor app or [cursor.com](https://cursor.com) on your phone and sign in.
2. Start a **Cloud Agent** on repo `Staticshock1013/CUNY-AI-Innovation-Challenge`.
3. Ask the agent to branch from `refinement/final-submission` (never push to team `main`).
4. Agent implements, runs `pytest`, summarizes.
5. **You review and approve** before merge into `refinement/final-submission`.
6. Railway auto-redeploys from that branch.
7. Verify on the live HTTPS URL + `/healthz`.

Do not enable unreviewed agent merges into the live deployment branch.

## Cloudflare Tunnel backup (Mac-dependent)

Only if Railway/Render are blocked:

```bash
cloudflared tunnel --url http://127.0.0.1:5001
```

This URL dies when the Mac sleeps or loses network. Prefer Railway.

## Known limitations

- Free Railway services may sleep after idle (cold start delay).
- Free volume max 0.5 GB.
- In-memory rate limits reset on redeploy and do not share across replicas (single replica is expected).
- Real SMS/email stay disabled for the public demo.
