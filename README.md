# PDF Merger Web App

A single-page web application for uploading multiple PDF files and merging them into one. Backend uses Python (Flask) with pypdf; frontend is simple HTML/CSS/JS. This repository is prepared for GitHub and Netlify without changing any functional behavior.

## Project Structure
- `app.py` — Flask server and merge endpoint
- `templates/index.html` — server-rendered front page
- `index.html` — static copy for Netlify
- `static/` — CSS/JS assets
- `requirements.txt` — Python dependencies
- `netlify.toml` — Netlify configuration (publish + proxy)
- `.gitignore` — GitHub-friendly ignores

## Run Locally (Backend + Frontend)
1. Python 3.10+ recommended.
2. In a terminal:
   - `python -m venv .venv`
   - `.\.venv\Scripts\python -m pip install --upgrade pip`
   - `.\.venv\Scripts\pip install -r requirements.txt`
   - `.\.venv\Scripts\python app.py`
3. Open `http://127.0.0.1:5000/`

## Netlify Deployment (Static Frontend)
Netlify hosts the static frontend. The backend must run elsewhere (e.g., Render, Railway, Fly.io). Netlify is configured to proxy `/merge` to your backend so the frontend code remains unchanged.

### Steps
1. Ensure your backend is deployed and reachable at `https://YOUR_BACKEND_HOST`.
2. Edit `netlify.toml`:
   - Replace `YOUR_BACKEND_HOST` with your actual backend hostname.
3. On Netlify:
   - Site configuration will read `netlify.toml` automatically.
   - Publish directory: use the repository root (`.`).
4. Frontend file:
   - Netlify serves the static `index.html` at the repository root.
   - Assets under `/static/...` are served as-is.
5. Behavior:
   - The browser calls `/merge`.
   - Netlify proxies `/merge` to your backend (`/merge` path preserved).

## GitHub: Initialize and Push
1. `git init`
2. `git add .`
3. `git commit -m "Prepare for GitHub and Netlify"`
4. Create a new repository on GitHub.
5. `git branch -M main`
6. `git remote add origin https://github.com/<your-username>/<repo-name>.git`
7. `git push -u origin main`

## Connect GitHub to Netlify
1. In Netlify, click “Add new site” → “Import from Git”.
2. Choose GitHub and select your repository.
3. Set Publish directory to `.`.
4. Deploy the site.
5. Verify the site opens and `/merge` requests are proxied to your backend.

## Security & Cleanliness Checklist
- No secrets or tokens committed.
- `.gitignore` excludes virtual env, caches, and local files.
- No debug prints or console logs added.
- All paths are repository-safe; static assets referenced with absolute root paths.

## Notes
- Functional behavior is unchanged. The static `index.html` mirrors `templates/index.html` to allow Netlify hosting of the frontend without altering the Flask app or client logic.
