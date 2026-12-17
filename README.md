# CR247 UAE - website (Vercel + GitHub)

This folder is the whole project. Put its contents in your GitHub repository (replace the old files) and Vercel deploys it.

## 1. Put it on GitHub / Vercel
1. In your GitHub repository, upload everything from this ZIP (keep the folder structure, including `dist`, `api`, `admin`, `images`).
2. In Vercel the project settings are read from `vercel.json` (build: `python3 build.py`, output: `dist`). Framework preset: Other.
3. Every commit redeploys automatically. If the build step ever fails, Vercel falls back to the ready-made `dist` folder.

## 2. Turn on the admin panel (once)
Vercel -> your project -> Settings -> Environment Variables (Production), then Redeploy:

| Name | Value |
|---|---|
| ADMIN_PASSWORD | the password you will type at /admin/ |
| SESSION_SECRET | any random text, 40+ characters |
| GITHUB_TOKEN | GitHub -> Settings -> Developer settings -> Fine-grained token, only this repository, permission "Contents: Read and write" |
| GITHUB_REPO | `your-github-name/your-repo-name` |
| GITHUB_BRANCH | `main` (only if your branch has another name) |

Then open `https://cr247uae.com/admin/`, log in, change phone, WhatsApp, email, GTM/GA4 ID, footer credit or the Liwa festival dates, and press Save.
The panel saves `site-config.json` to GitHub; Vercel rebuilds and the change goes live on every page in 1-2 minutes.
The token never reaches the browser. Wrong passwords are limited. Only IDs and plain text are accepted (no code).

## 3. Files
- `site-config.json`  the settings the admin panel edits (you can also edit it by hand)
- `config.py`, `data.py`, `services_content.py`, `build.py`  content and generator (`python3 build.py` rebuilds `dist`)
- `api/`  the three admin functions   |   `admin/index.html`  the admin page (not in the sitemap, noindex)
- `images/`, `ref_style.css`, `extra.css`, `app.js`  design assets

## 4. After launch
Submit `https://cr247uae.com/sitemap.xml` in Google Search Console, and use the same business name and phone in your Google Business Profile.
Tyre replacement, flat tyre assistance, battery replacement and battery jump start: linked from the footer (tyre and battery replacement also on the homepage).
