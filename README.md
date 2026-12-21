# Stanford CS 329Z — Visual Learning Web (Fall 2026)

An unofficial, standalone, interactive visual study portal for **Stanford CS 329Z: Engineering AI Agents (Fall 2026)**.

Built with a warm Stanford Academic Editorial design (light **Sandstone** default + dark **Obsidian** mode), it unites all 19 official lectures, companion deep-dives, concept guides, debugging field notes, runnable labs, visual diagrams, official course repositories, student paper videos, and a lazy-loaded split dataset in a single zero-build static web app.

---

## Features

- **5-Stage Curriculum Home**: All 19 official Fall 2026 lectures with clean text-forward cards, clickable companion sub-parts (`L01a`, `L01b`, `L02a`, `L02b`, `L03a`, etc.), direct **Lecture**, **Video**, **Slide**, and **Code** links, study progress bars, and resume-reading card.
- **Interactive Knowledge Web (`#graph`)**: Proportional 5-stage **Curriculum Flow** and **Radial Focus** layouts with cubic Bezier edges, type filters, live autocomplete search, zoom/pan/auto-fit, and deduplicated **Debugging Field Notes** in the Inspector.
- **Visual Diagrams Explorer (`#diagrams`)**: All **174** SVG/PNG diagrams with topic/stage/status/debug filters, full-size split inspector modal, and review tracking.
- **Tracks & Debugging Playbooks (`#tracks`)**: **3** guided study tracks and **10** failure-debugging playbooks extracted from `STUDY_GUIDE.md`.
- **Student Paper Videos (`#paper-videos`)**: **14** research explainer videos organized across all **7** official course themes with embedded modal player and watch tracking.
- **Complete Library (`#library`) & Glossary (`#glossary`)**: Instant live search across **174** documents and **91** glossary terms (with A–Z filter, flashcard self-check mode, and cross-reference reverse index).
- **Editorial Document Reader (`#read/...`)**: Wide, responsive reading column with active scroll-spy **On this page** TOC, collapsible `<details>` callouts, code copy buttons, local **My Study Notes**, and a right-rail **Ask NotebookLM** prompt builder (`Explain | Debug | Compare`).
- **Command Palette (`Ctrl+K`) & Local Cache**: Search everything instantly; all progress, bookmarks, notes, and reading preferences persist locally in `localStorage` (`cs329z_learner_cache_v2`) with Export / Import / Reset JSON.
- **Zero-CORS Static Architecture**: Works both over HTTP and directly via `file:///` using lazy-loaded JSONP document chunks (`data/manifest.js` + `data/docs/*.js`).

---

## Repository Structure

```text
cs329z-visual-web/
├── index.html          # Self-contained frontend app (HTML + CSS + JS)
├── build_site.py       # Static dataset builder from cs329z-learning-notes + official metadata
├── data/
│   ├── manifest.js     # Course metadata, graph edges, tracks, glossary, gallery, paper videos
│   └── docs/           # 174 lazy-loaded document bodies (one .js chunk per page)
├── assets/             # 174 course SVG/PNG diagrams and lab visuals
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

Then open `http://127.0.0.1:8766/`.

### Option 2: Direct file open

Double-click `index.html` — lazy-loaded document chunks work over `file:///` without CORS errors.

---

## Rebuild the Dataset (Optional)

If you pull updates from `bohr109/cs329z-learning-notes`, regenerate `data/` and `assets/`:

```bash
python build_site.py --repo /path/to/cs329z-learning-notes --out .
```

---

## Sources & Attribution

- **Primary Wiki Content & Diagrams:** [`bohr109/cs329z-learning-notes`](https://github.com/bohr109/cs329z-learning-notes) (CC BY 4.0 for writing and diagrams, MIT for example code) — built from commit `c33c136`.
- **Official Course Site:** [Stanford CS 329Z: Engineering AI Agents](https://cs329z.stanford.edu/)
- **Official Student Paper Videos:** [cs329z.stanford.edu/paper-videos.html](https://cs329z.stanford.edu/paper-videos.html)
- **Official Course GitHub Org:** [github.com/orgs/cs329z/repositories](https://github.com/orgs/cs329z/repositories)
- **Shared Course NotebookLM:** [Google NotebookLM](https://notebook.google.com/notebook/fadc5994-9be4-4987-8e0f-b4103c3c6674)

---

## License & Disclaimer

- Interface and builder code (`index.html`, `build_site.py`): **MIT License**.
- Included wiki markdown data (`data/`) and diagrams (`assets/`): attributed to **`bohr109/cs329z-learning-notes`** under **CC BY 4.0** (writing/diagrams) and **MIT** (example code).
- Official lecture slides, videos, syllabus, and paper videos belong to Stanford CS 329Z and their respective authors.
- This is an **unofficial community visual study interface**, not affiliated with Stanford University.
