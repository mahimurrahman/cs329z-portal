# CS 329Z Portal — Visual Learning Web (Fall 2026)

[![Live Portal](https://img.shields.io/badge/Live%20Portal-cs329z--portal.vercel.app-8C1515?style=for-the-badge)](https://cs329z-portal.vercel.app)
[![Docs](https://img.shields.io/badge/Documents-174%20Local-007C92?style=for-the-badge)](#features)
[![Diagrams](https://img.shields.io/badge/Diagrams-174%20Local-175E54?style=for-the-badge)](#features)
[![License](https://img.shields.io/badge/Code-MIT%20%7C%20Content-CC%20BY%204.0-6B3FA0?style=for-the-badge)](#license--disclaimer)

An unofficial, **100% standalone**, interactive visual study portal for **Stanford CS 329Z: Engineering AI Agents (Fall 2026)**.

Every lecture note, concept guide, debugging field note, and diagram is stored locally in this repository — **zero external note dependencies**, zero build step, and works both online and offline.

👉 **Live Site:** [cs329z-portal.vercel.app](https://cs329z-portal.vercel.app)

---

## Features

- **5-Stage Curriculum Home**: All **19 official Fall 2026 lectures** with clean editorial cards, clickable companion sub-parts (`L01a`, `L01b`, `L02a`, `L02b`, `L03a`, etc.), direct **Lecture**, **Video**, **Slide**, and **Code** links, study progress bars, and resume-reading card.
- **Interactive Knowledge Web (`#graph`)**: Proportional 5-stage **Curriculum Flow** and **Radial Focus** layouts with cubic Bezier edges, type filters, live autocomplete search, zoom/pan/auto-fit, and deduplicated **Debugging Field Notes**.
- **Visual Diagrams Explorer (`#diagrams`)**: All **174** SVG/PNG/GIF diagrams with topic, stage, status, and debug filters, full-size split inspector modal, and review tracking.
- **Tracks & Debugging Playbooks (`#tracks`)**: **3** guided study tracks and **10** failure-debugging playbooks.
- **Student Paper Videos (`#paper-videos`)**: **14** research explainer videos organized across all **7** official course themes with embedded modal player and watch tracking.
- **Complete Library (`#library`) & Glossary (`#glossary`)**: Instant search across **174** documents and **91** glossary terms (A–Z filter, flashcard self-check mode, and cross-reference reverse index).
- **Editorial Document Reader (`#read/...`)**: Wide, responsive reading column with active scroll-spy **On this page** TOC, collapsible `<details>` callouts, code copy buttons, local **My Study Notes**, and a right-rail **Ask NotebookLM** prompt builder (`Explain | Debug | Compare`).
- **Command Palette (`Ctrl+K`) & Local Cache**: All progress, bookmarks, notes, and reading preferences (`Sandstone` light / `Obsidian` dark) persist locally in `localStorage` (`cs329z_learner_cache_v2`) with JSON Export / Import / Reset.
- **Zero-CORS Static Architecture**: Works over HTTP/HTTPS and directly via `file:///` using lazy-loaded JSONP document chunks (`data/manifest.js` + `data/docs/*.js`).

---

## Repository Structure

```text
cs329z-portal/
├── index.html          # Self-contained frontend app (HTML + CSS + JS)
├── build_site.py       # Static dataset builder from markdown notes + official metadata
├── data/
│   ├── manifest.js     # Course metadata, graph edges, tracks, glossary, gallery, paper videos
│   └── docs/           # 174 lazy-loaded document bodies (one .js chunk per page)
├── assets/             # 174 course SVG/PNG/GIF diagrams and lab visuals
├── .gitignore
├── .nojekyll           # Ensures static files serve unmodified on GitHub Pages
├── LICENSE
└── README.md
```

---

## Run Locally

### Option 1: Local HTTP server (recommended)

```bash
python -m http.server 8766
```

Open `http://127.0.0.1:8766/` in your browser.

### Option 2: Direct file open

Double-click `index.html` — lazy-loaded document chunks work over `file:///` without CORS errors.

---

## Deploy Your Own

This repo is ready to deploy as a static site with **zero build configuration**:

- **Vercel:** Import repo → Framework Preset: **Other** → Leave Build/Output empty → **Deploy**.
- **GitHub Pages:** Settings → Pages → Deploy from branch `main` / `/ (root)`.

---

## Rebuild the Dataset (Optional)

If you ever want to pull fresh updates from an upstream notes repo and regenerate `data/` and `assets/`:

```bash
python build_site.py --repo /path/to/cs329z-learning-notes --out .
```

---

## Sources & Attribution

- **Primary Wiki Content & Diagrams:** [`bohr109/cs329z-learning-notes`](https://github.com/bohr109/cs329z-learning-notes) (CC BY 4.0 for writing and diagrams, MIT for example code) — snapshotted locally from commit `c33c136`.
- **Official Course Site:** [Stanford CS 329Z: Engineering AI Agents](https://cs329z.stanford.edu/)
- **Official Student Paper Videos:** [cs329z.stanford.edu/paper-videos.html](https://cs329z.stanford.edu/paper-videos.html)
- **Official Course GitHub Org:** [github.com/orgs/cs329z/repositories](https://github.com/orgs/cs329z/repositories)
- **Shared Course NotebookLM:** [Google NotebookLM](https://notebook.google.com/notebook/fadc5994-9be4-4987-8e0f-b4103c3c6674)

---

## License & Disclaimer

- Interface and builder code (`index.html`, `build_site.py`): **MIT License**.
- Included wiki markdown data (`data/`) and diagrams (`assets/`): attributed to **`bohr109/cs329z-learning-notes`** under **CC BY 4.0** (writing/diagrams) and **MIT** (example code).
- Official lecture slides, videos, syllabus, and paper videos belong to Stanford CS 329Z and their respective authors.
- This is an **unofficial community visual study portal**, not affiliated with Stanford University.
