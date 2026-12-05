# Publishing THE GRAND LINE (step by step)

Nothing in this folder has been committed or pushed. You are in control.

## 0. What you need to know first
- A GitHub **profile README** lives in a **public repository named exactly like your username**: `saurav-bhatt798/saurav-bhatt798`.
  (I checked: that repository does not exist yet, so nothing of yours will be overwritten.)
- This folder *is* that repository's root. `README.md`, `assets/`, `scripts/`, `docs/` and `.github/` all go in.

## 1. Create the repository
1. github.com → **New repository** → name: `saurav-bhatt798` → **Public**.
2. Tick **Add a README** only if you plan to clone first; otherwise leave it empty.

## 2. Upload the files
```bash
cd saurav-bhatt798            # this folder
git init -b main
git add .
git status                    # review what will be committed
git commit -m "feat: The Grand Line profile"
git remote add origin https://github.com/saurav-bhatt798/saurav-bhatt798.git
git push -u origin main
```
(Or drag-and-drop the folder contents in the GitHub web UI, including the hidden `.github` folder.)

## 3. Turn on the workflows (one time)
1. Repo → **Settings → Actions → General → Workflow permissions** → choose **Read and write permissions** (needed so the two workflows can commit their generated SVGs). Save.
   Each workflow still declares `permissions: {}` at top level and requests only `contents: write` inside its single job. No other permission is used.
2. Repo → **Actions** tab → run each workflow once with **Run workflow**:
   - **Voyage Log - Contribution Snake** → replaces the placeholder with your real snake.
   - **Bounty Board - GitHub Stats** → fills in stars, contributions and recent activity.
3. After that they refresh automatically twice a day.
   GitHub pauses scheduled workflows after ~60 days with no repository activity. If that happens, press **Enable workflow** in the Actions tab.

## 4. Check it
Open `https://github.com/saurav-bhatt798` in a normal window **and** a private window, in both light and dark theme (Settings → Appearance). Look for: hero animation, all images loading, the map links jumping to the right sections, and the snake switching with the theme.

## 5. Local checks before every push
```bash
python3 scripts/build_assets.py      # regenerates all artwork (optional, deterministic)
python3 scripts/validate.py          # links, anchors, alt text, SVG safety, workflow sanity
python3 scripts/make_preview.py      # then open docs/preview.html: every asset on light + dark
```

## 6. Things I need YOU to confirm (honesty notes)
1. **Project names.** There is no repo literally called "Campus Event Management System" or "Student Knowledge Repository" on your account. I used the closest real repos: `final-2025` (package name *smart-event-manager*, Express + Mongoose) and `student-analysis-system`. If one of your *private* repos or a differently named repo is the real one, edit the matching `mission(...)` entry in `scripts/build_assets.py`, rebuild, and update the README link.
2. **AI/ML projects.** I found no original ML repository, only a fork of Vercel's chatbot template, which is labelled **FORK**. Add a real ML project to the missions list when you publish one.
3. **Stack vs. skills.** You listed MySQL; your public repos use MongoDB and Firebase. Both are shown honestly (skills in Zoro's section, repo stacks on mission cards). Add MongoDB/Firebase to the skill cards if you want them there.
4. **Live demos.** None are listed in your repo metadata, so each card says "not published yet". Add the URL to the line under the card when you deploy.
5. **Ambition text** in the Captain's Domain is written in a neutral voice; rewrite it in your own words.
6. **Contact.** Only GitHub and LinkedIn are included. No email was provided, so none is shown.
7. **Stats.** The bounty board ships with a verified snapshot (0 followers, 29 public repos; stars and contributions show an em dash) until the first workflow run fills in live values.
