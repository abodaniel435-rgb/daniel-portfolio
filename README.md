# Daniel Abo — Developer Portfolio

A premium, multi-page portfolio for **Daniel Abo**, full-stack developer and AI/ML specialist in Lagos, Nigeria.

The site showcases **six projects**, and every one of them is live:

| Project | Live site | GitHub repo |
| --- | --- | --- |
| ThatGuys Automobile | https://abodaniel435-rgb.github.io/thatguys-automobile/ | https://github.com/abodaniel435-rgb/thatguys-automobile |
| Hotel Miramar SG | https://hotel-miramar-production.up.railway.app/ | Not published yet |
| Acre & Atlas | https://abodaniel435-rgb.github.io/acre-atlas/ | https://github.com/abodaniel435-rgb/acre-atlas |
| KINETIQ | https://abodaniel435-rgb.github.io/kinetiq/home/ | https://github.com/abodaniel435-rgb/kinetiq |
| Campus Coin | https://campus-coin-production.up.railway.app/ | Not published yet |
| CurrenSee | https://danielwebservices.com/curensee/ | Not published yet |

Every project card carries a green **LIVE** status badge (set only after the live URL was checked), a visible **LIVE DEMO** button that opens the running site in a new tab, a **GitHub** button where a public repository exists (the three catalogue platforms), and an internal **Case study** link. Clicking the card body also opens the live site in a new tab. Each case study adds a deployment card (frontend, backend, database) and the current hosting caveats, including the Railway Trial credit limit and the limits of the CurrenSee product preview. The GitHub repositories hold the published frontend builds.

---

## What is in this project

| Page | Route | Purpose |
| --- | --- | --- |
| Home | `#/` | Animated hero, the six live projects, capabilities, process |
| Projects | `#/projects` | The six projects, each linked to its live site |
| Project detail | `#/projects/:slug` | Story, stack, deployment details, LIVE DEMO button, GitHub repo link where available, previous/next navigation |
| About | `#/about` | Profile, skill groups, experience, timeline, working principles |
| Contact | `#/contact` | Working form plus direct email/phone/GitHub details |
| Not found | any unknown route | Helpful recovery links |

### Stack

- **React 18** + **Vite 6**
- **React Router 6** with `HashRouter` — deep links work on GitHub Pages without a 404 rewrite
- **Framer Motion** for scroll reveals and page transitions
- **lucide-react** icons
- Hand-written CSS design system (no UI framework)
- Canvas particle network + bundled SVG artwork

No backend, no database and no API keys are required.

---

## Run it in VS Code

1. Open the `daniel-portfolio` folder in VS Code.
2. Open a terminal (`Ctrl` + `` ` ``).
3. Install dependencies:

   ```powershell
   npm install
   ```

4. Start the dev server:

   ```powershell
   npm run dev
   ```

   Vite opens `http://localhost:5173` automatically.

5. Edit files under `src/`. Changes hot-reload.

### Production build

```powershell
npm run build
npm run preview
```

`npm run build` writes a static site to `dist/`. `npm run preview` serves that build locally at `http://localhost:4173`.

---

## Contact form

The form posts JSON directly to **Static Forms** (`https://api.staticforms.dev/submit`) using the public form alias declared at the top of `src/pages/Contact.jsx`. A Static Forms access key is a public form identifier (not a secret credential), and the sending domain is the browser on GitHub Pages, so no backend is needed. The account/form is verified for `abodaniel435@gmail.com`; live submissions on 29 Dec 2026 arrived in that Gmail inbox from `Static Forms <no-reply@staticforms.dev>` with the visitor's address as `Reply-To`.

To change the receiving address, update the Static Forms form settings in the Static Forms dashboard and replace the alias near the top of `src/pages/Contact.jsx`.

The UI is honest about this:

- While sending, it shows a sending state.
- On a confirmed relay response, it shows a sent state.
- On any failure (offline, network error, non-JSON response, HTTP error), it shows an error and a prefilled `mailto:` fallback containing the visitor's text — it never claims the message was delivered.
- If the relay accepts the request but does not confirm delivery, the form says so and keeps the text visible.

### Notes

- The form includes a hidden honeypot field; submissions that fill it are ignored.
- No data is stored by this site. Static Forms relays the message to email.
- Static Forms free tier: 250 submissions per 30 days on one form. Rapid bursts or repeats can be accepted (`success: true`) without being delivered, so space out tests and confirm arrival in the inbox rather than relying on the API response alone.
- FormSubmit (`formsubmit.co`) is not used here; it proved unreliable during live testing and is only kept as a fallback in the backend notification relay for the other projects.

---

## Deploy the portfolio to GitHub Pages

### Option A — GitHub Actions (recommended)

This folder includes `.github/workflows/deploy.yml`.

1. Create or use the GitHub repository that should host the portfolio, for example `abodaniel435-rgb/daniel-portfolio`.
2. Push this project so `.github/workflows/deploy.yml` is at the repository root.
3. In **Settings → Pages**, set **Source** to **GitHub Actions**.
4. Push to `main`. The workflow installs, builds and deploys `dist/`.
5. The site appears at `https://<username>.github.io/<repository>/`.

`vite.config.js` uses `base: './'`, so the build works at any sub-path. `.nojekyll` is included so GitHub Pages serves assets that start with an underscore.

### Option B — manual upload

```powershell
npm run build
```

Upload the **contents** of `dist/` to the branch/folder GitHub Pages serves (`gh-pages` branch or `/docs`), keeping `.nojekyll` at the root of the published folder.

### Important repository note

The existing `daniel-portfolio` GitHub Pages repository is served in legacy mode from `main /`. It holds this portfolio's built files at the repository root alongside older archive folders (`sites/`, `apps/`, `demos/`, `tools/`, `rebuilds/`, `originals/`, `work/`). To update the live site, build `dist/` and copy its contents to the repository root (replace `index.html`, `404.html`, `assets/`, `images/`, `projects/`, `favicon.svg`, `robots.txt`, `sitemap.xml` and `README.md`) while leaving the archive folders untouched. Alternatively, use the Actions workflow in a clean repository by setting **Settings → Pages → Source** to **GitHub Actions**.

---

## How the six live sites are hosted

The three catalogue platforms are built from their own project folders in this workspace and published as separate GitHub Pages repositories:

| Platform | Source folder | Published repository |
| --- | --- | --- |
| ThatGuys Automobile | `automobile-platform/` | `abodaniel435-rgb/thatguys-automobile` |
| Acre & Atlas | `acre-atlas-platform/` | `abodaniel435-rgb/acre-atlas` |
| KINETIQ | `KINETIQ-Platform/` | `abodaniel435-rgb/kinetiq` |

Each build uses a repository-specific base path (`--base=/<repo>/`), and each published folder contains `index.html`, `404.html` (copy of `index.html`, so deep links resolve) and `.nojekyll`. All three front ends include mobile hamburger navigation and were re-verified at 320px-1440px after the responsive pass.

### Hotel Miramar SG - Flask + SQLite on Railway

Hotel Miramar SG lives in `hotel-miramar-live/` and runs as its own service (`hotel-miramar`) in the `daniel-portfolio-apis` Railway project, at <https://hotel-miramar-production.up.railway.app/>.

- **One Docker image:** a single gunicorn worker with eight threads runs the server-rendered Flask app (`wsgi:app`) on Railway's `PORT`, serving the public site, guest accounts and the staff dashboard from the same origin.
- **Persistent data:** SQLite lives at `/data/hotel_miramar.db` and staff room uploads at `/data/uploads` on the `hotel-miramar-volume` Railway volume, so accounts, bookings and uploaded photos survive restarts and redeploys. The app seeds five sample rooms, approved testimonials and a private admin account on first boot.
- **Sign-in landing and sessions:** `/` is the sign-in entry point. Guests are redirected to `/auth/login`; signed-in users go to their dashboard. There is no Remember Me option and the session is non-persistent, so closing and reopening the browser requires signing in again.
- **Configuration:** `FLASK_ENV=production`, `SECRET_KEY`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `DATABASE_URL=sqlite:////data/hotel_miramar.db`, `UPLOAD_FOLDER=/data/uploads`, `SEED_DEMO_DATA=true`, `MAIL_TRANSPORT=relay`, `STATICFORMS_API_KEY`, `FORMSUBMIT_EMAIL=abodaniel435@gmail.com`, `MAIL_SUPPRESS_SEND=false` and `PUBLIC_BASE_URL` are set on the `hotel-miramar` service. Admin credentials and keys are not published in this README.
- **Health check:** `railway.toml` points Railway at `/`.
- **Known limits:** the public demo has no payment gateway; bookings are requests that staff approve. Owner notifications for contact messages and booking requests are delivered through the Static Forms HTTPS relay (verified live 29 Dec 2026). Railway blocks outbound SMTP, so guest confirmations, booking-status emails and password-reset links are not sent. The Railway workspace is on a Trial plan with limited credit; Static Forms' free tier allows 250 submissions per 30 days on one form and can silently suppress rapid bursts even when it returns `success: true`.

### Campus Coin — full-stack on Railway

Campus Coin lives in `campus-coin-platform/` and runs as its own service in the `daniel-portfolio-apis` Railway project, at <https://campus-coin-production.up.railway.app/>.

- **One Docker image:** a Node stage builds the React front end with `VITE_API_URL=/api`; a Python stage installs `requirements-prod.txt` (Django REST Framework, SimpleJWT, Gunicorn, WhiteNoise) and serves the built app and API from the same origin.
- **Persistent accounts:** SQLite lives at `/data/db.sqlite3` on the `campus-coin-volume` Railway volume. `start.sh` runs migrations, seeds default categories and starts Gunicorn. Accounts and ledgers survive sign-out, redeploys and restarts.
- **Configuration:** `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, `DJANGO_ALLOWED_HOSTS`, `USE_SQLITE=true`, `SQLITE_PATH=/data/db.sqlite3`, `FRONTEND_URL` and `CSRF_TRUSTED_ORIGINS` are set on the `campus-coin` service.
- **Health check:** `GET /health` returns `{"status":"ok"}`; `railway.toml` points Railway at it.
- **Rollback and redeploy:** styling backup and restore steps are in `campus-coin-platform/RESTORE.md`.

### CurrenSee — product preview on danielwebservices.com

CurrenSee lives at <https://danielwebservices.com/curensee/> on shared hosting. The front end is static HTML, CSS and JavaScript (Bootstrap and Chart.js from CDNs) and the working copy of those 24 front-end files is archived at `new_portfolio/originals/currensee/`; the PHP API it calls under `/curensee/api/` is served from the same host and is not part of this portfolio repository. There is no public GitHub repository for it.

- **What is live:** the public login and marketing pages, the conversion dashboard, a searchable 36-currency converter (35 fiat plus Bitcoin), Money Lens, Move Me, alerts, history, news, pricing, help and legal pages. A health check at `/curensee/api/health.php` returned `{"ok":true}` while the entry was added.
- **Backend wiring:** the front end calls PHP endpoints under `/curensee/api/` for registration, login, sessions, password reset, history, alerts, support messages and Paystack checkout. A fake-credential login attempt returned `401 Invalid email or password.` during review; no public account or payment was made, so persistence beyond the browser and the Paystack flow were not confirmed end to end.
- **Fallback mode:** if `api/health.php` does not answer, the front end falls back to browser `localStorage` and `sessionStorage`. The privacy and FAQ pages still describe that browser-only prototype.
- **Known limits:** rates and news depend on third-party providers (ExchangeRate-API, CoinGecko / CryptoCompare / Coinbase for Bitcoin, and a Google News RSS feed through rss2json), so they can fail. The 30-day trend chart is labelled simulated, the daily change percentages on the news market tiles are generated in the browser, and Money Lens / Move Me use indicative cost tables. Alerts are checked while the page is open (every 60 seconds and on focus) with no background or email push; the free plan allows two active alerts and five history entries.
- **Test data:** no seeded public account exists. The card and case-study screenshot (`public/projects/curensee.jpg`) is the public login page.

### Live APIs behind the published sites

The published Pages frontends are wired to the three real Node/SQLite backends, which run in one always-on container on Railway (`live-hosting/cloud/`) behind a shared path-prefix gateway. Hotel Miramar SG and Campus Coin each run as their own Flask/Django service in the same Railway project with their own volumes. Each Pages repository carries a small runtime `api-base.json` next to its `index.html`:

| Project | Gateway prefix | API address in `api-base.json` |
| --- | --- | --- |
| ThatGuys Automobile | `/auto` | `https://portfolio-apis-production.up.railway.app/auto` |
| Acre & Atlas | `/acre` | `https://portfolio-apis-production.up.railway.app/acre` |
| KINETIQ | `/kinetiq` | `https://portfolio-apis-production.up.railway.app/kinetiq` |

Each app fetches `api-base.json` before React renders, so a changed API domain only needs that small JSON file committed to the Pages repository - not a frontend rebuild. The container listens on Railway's `PORT`, routes `/kinetiq`, `/auto` and `/acre` to the matching backend, and stores their SQLite databases on a persistent volume mounted at `/data`.

- **No PC required:** the published sites run the same flows as a local VS Code run - browsing, accounts, bookings and enquiries, admin dashboards and the KINETIQ coach all use the Railway APIs and their databases. Visitors on mobile data or any network are served directly.
- **If Railway is unreachable:** bundled catalogue data still renders the read-only pages, and every write action fails with a clear message instead of pretending to succeed.
- **Hosting caveat:** the Railway workspace is on a Trial plan with limited credit. Keep an active plan/credit in Railway for the service to stay online; see `live-hosting/cloud/README.md` for deployment, backups and plan notes. The old PC tunnel is retired and its startup shortcut has been removed.

### Rebuilding a platform for its own sub-path

```powershell
# KINETIQ
cd KINETIQ-Platform/frontend
npm run build -- --base=/kinetiq/

# ThatGuys Automobile
cd automobile-platform/frontend
$env:VITE_BASE_PATH = '/thatguys-automobile/'
$env:VITE_SITE_URL = 'https://abodaniel435-rgb.github.io/thatguys-automobile'
npm run build

# Acre & Atlas
cd acre-atlas-platform/frontend
$env:VITE_BASE_PATH = '/acre-atlas/'
$env:VITE_SITE_URL = 'https://abodaniel435-rgb.github.io/acre-atlas'
npm run build
```

After each build, copy `dist/index.html` to `dist/404.html` and add an empty `.nojekyll`; then publish `dist/` to the matching repository under `live-hosting/repos/`. Hotel Miramar SG is not a static build: deploy it from `hotel-miramar-live/` with `railway up --service hotel-miramar`, and `railway.toml` plus the Dockerfile handle the rest.

---

## Project structure

```text
daniel-portfolio/
├─ .github/workflows/deploy.yml   # GitHub Pages CI
├─ public/
│  ├─ projects/                   # 6 real project screenshots (1200×750)
│  ├─ images/                     # hero background, OG cover
│  ├─ favicon.svg
│  └─ .nojekyll
├─ src/
│  ├─ assets/hero-bg.svg
│  ├─ components/                 # Header, Footer, Layout, cards, reveals, SEO
│  ├─ data/
│  │  ├─ profile.js               # CV-derived profile, skills, experience
│  │  └─ projects.js              # the six-project registry
│  ├─ lib/assets.js               # image path helper
│  ├─ pages/                      # Home, Projects, ProjectDetail, About, Contact, NotFound
│  ├─ styles/global.css           # design system
│  ├─ App.jsx
│  └─ main.jsx
├─ index.html
├─ vite.config.js
└─ package.json
```

### Editing project content

All project records are in `src/data/projects.js`. Each entry has:

```js
{
  slug, name, group, categoryLabel, year, status, tagline, summary, problem,
  approach, features: [], stack: [], metrics: [], image, live, demo, source,
  honesty, featured
}
```

Set `live` or `source` to `null` when a link is not genuinely available. The UI then hides the button and explains why instead of showing a dead link.

---

## Design and accessibility

- Dark palette: midnight black, charcoal, navy, electric blue, cyan, violet
- Animated hero, parallax background, scroll reveals, floating elements, interactive cards
- Keyboard-visible focus states, skip link, reduced-motion support
- Responsive from 320px to ultrawide
- Lazy-loaded screenshots with explicit dimensions
- Per-page title, description, Open Graph and Twitter metadata
- `Person` JSON-LD structured data in `index.html`

---

## Create a ZIP archive

From the folder that contains `daniel-portfolio`:

```powershell
Compress-Archive -Path "daniel-portfolio" -DestinationPath "daniel-abo-portfolio.zip" -Force
```

The archive includes source, public assets, README (with run and deployment instructions) and deployment workflow. `node_modules/` and `dist/` are excluded by `.gitignore` and should not be added manually.

---

## Verification checklist

- `npm run build` completes without errors
- Home, Projects, Project detail, About, Contact and 404 render
- Each project card opens its live site in a new tab
- Each case-study link opens the right detail page
- Contact form shows sending, sent, relay-notice and failure states honestly
- Layout works at 390px, 768px, 1280px and 1440px
- No console errors or horizontal scroll

---

## Contact

- **Email:** [abodaniel435@gmail.com](mailto:abodaniel435@gmail.com)
- **Phone:** [+234 703 808 2491](tel:+2347038082491)
- **GitHub:** [github.com/abodaniel435-rgb](https://github.com/abodaniel435-rgb)
- **Location:** Lagos, Nigeria
