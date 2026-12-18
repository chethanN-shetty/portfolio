# Chethan N Shetty — Python Portfolio

A personal portfolio built **100% in Python, HTML, and CSS** with **zero JavaScript**.

- **Zero JS:** No React, no Node.js required, no `<script>` tags. Even the Dark/Light theme switcher and expandable architecture notes run purely on native HTML + CSS.
- **Data-driven in Python:** All resume sections live in `portfolio/data.py`.
- **Two deployment modes:**
  1. **Static build (`build.py`)** — Uses Python's standard library only (no `pip install` needed) to output `dist/` for **100% free** hosting on **GitHub Pages** or **Cloudflare Workers (Static Assets)**.
  2. **Live FastAPI server (`app.py`)** — Optional FastAPI app exposing `/` and `/api/profile` for free Python hosting on **Render** or **Hugging Face Spaces**.

## Project Structure

- `portfolio/data.py` — Your bio, projects, experience, skills, education, and certifications
- `portfolio/render.py` — Pure Python HTML generator with automatic HTML escaping
- `static/styles.css` — Responsive dark/light theme and print stylesheet
- `build.py` — Static builder (`dist/`) and local preview server
- `app.py` — Optional FastAPI web server
- `.github/workflows/deploy.yml` — Automatic free GitHub Pages deployment on push to `main`
- `wrangler.jsonc` — Cloudflare Workers Static Assets config

## Local Preview (No dependencies needed)

```powershell
python build.py --serve
```

Then open `http://127.0.0.1:8000` in your browser.

*(If `python` isn't on your PATH on Windows, use `C:\Users\LIKI\AppData\Local\Programs\Python\Python314\python.exe build.py --serve`.)*

## Run Tests

```powershell
python -m unittest discover -s tests -v
```

## Free Deployment Options

### Option 1: GitHub Pages (Recommended — Free, No Cold Starts)
1. Create a new public repo on GitHub (e.g., `chethan-portfolio` or `chethanN-shetty.github.io`).
2. Push this project to the `main` branch.
3. In your GitHub repo, go to **Settings -> Pages -> Source** and select **GitHub Actions**.
4. The included `.github/workflows/deploy.yml` automatically runs `python build.py` and publishes `dist/` for free!

### Option 2: Cloudflare Workers Static Assets (Free Global CDN)
1. Connect your GitHub repo in the Cloudflare Dashboard (**Workers & Pages -> Create -> Import a repository**).
2. Set the deploy command to `npx wrangler deploy`. `wrangler.jsonc` runs `python build.py` before deployment, generating the `dist/` directory configured for static assets. Python must be available in the build environment.

### Option 3: Render (Free Live FastAPI Service)
1. Push this repo to GitHub.
2. Create a new **Web Service** on Render pointing to the repo:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app:app --host 0.0.0.0 --port $PORT`
