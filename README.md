# Autonomous Driving Wiki

An intuition-first, cross-linked knowledge base for autonomous-driving research: papers, systems, datasets, benchmarks, and core concepts.

This is an independent project built from the wiki engine in [my-llm-wiki](https://github.com/MuhammadSaqlainAslam/my-llm-wiki). Its content, metadata, discovery topics, comparison fields, and reading paths focus on autonomous driving.

## What is included

- **23 curated starter papers and systems** covering 3D perception, sensor fusion, prediction, planning, end-to-end driving, simulation, datasets, world models, and language-based driving
- **26 concept notes** with cross-links to concrete papers
- Four reading paths plus a dataset and evaluation path in `wiki/Home.md`
- Full-text search, tags, timelines, reading progress, backlinks, and paper comparison
- Interactive D3 knowledge graph colored by driving theme
- Citation Explorer with Semantic Scholar updates
- Agent-assisted arXiv, GitHub, blog, and conference discovery
- Static GitHub Pages deployment with validation

Starter notes summarize architectures and evaluation protocols without copying benchmark tables. Exact results should be read in the linked source paper. A citation count of zero means the first citation refresh has not run yet.

## Themes

1. Foundations
2. 3D Perception
3. Sensor Fusion
4. Prediction
5. Planning & Control
6. End-to-End Driving
7. World Models
8. VLM / VLA Driving
9. Maps & Localization
10. Simulation
11. Datasets & Benchmarks
12. Safety & Deployment

## Repository structure

```text
my-autonomous-driving-wiki/
├── wiki/                    # Obsidian-compatible Markdown vault
│   ├── Home.md              # Concept map and reading paths
│   ├── 000 Index.md         # Full content index
│   ├── Citation Map.md      # Sources and citation conventions
│   └── *.md                 # Papers, concepts, datasets, and systems
├── raw/                     # Source PDFs, normally gitignored
├── docs/                    # Static website and generated JSON
├── build.py                 # Markdown → searchable site data
├── build_wiki.py            # PDF → structured note using Claude
├── agent.py                 # Research discovery and citation maintenance
├── tests/                   # Python and JavaScript validation
└── .github/workflows/       # Test, deploy, and monthly citation jobs
```

## Run locally

Python 3.10+ and Node.js are recommended.

```bash
python3 -m pip install -r requirements.txt
python3 build.py
python3 -m http.server 8000
```

Open:

- `http://localhost:8000/docs/index.html` — browse and search
- `http://localhost:8000/docs/graph.html` — knowledge graph
- `http://localhost:8000/docs/note.html?id=UniAD` — permanent article URL

`build.py` needs only `pyyaml` and `markdown`. The LLM-powered ingestion scripts additionally need `anthropic` and `pymupdf`.

## Validate

```bash
python3 -m unittest discover -s tests -v
node --test tests/*.test.mjs
python3 build.py
git diff --exit-code
```

The build warns about unresolved wikilinks. GitHub Actions runs validation before deployment.

## Note format

Papers use YAML frontmatter followed by an intuition-first explanation:

```yaml
---
title: "UniAD"
note_type: paper
year: 2022
venue: "CVPR 2023"
arxiv: "2212.10156"
theme: end-to-end-driving
task: "planning-oriented unified autonomous driving"
modalities: [camera]
datasets: [nuScenes]
code: "https://github.com/OpenDriveLab/UniAD"
tags: [end-to-end-driving, autonomous-driving]
citation_count: 0
tldr: "A planning-oriented architecture connecting perception, prediction, occupancy, and planning."
---
```

Supported `note_type` values are `paper`, `concept`, `dataset`, `benchmark`, `simulator`, `system`, `reference`, and `navigation`.

Paper sections cover the driving problem, inputs and outputs, architecture intuition, mechanism, training and evaluation, reported results, limitations, and related concepts. Use `[[Wikilinks]]` that exactly match another note's filename.

## Add a paper manually

1. Download the source PDF into `raw/`.
2. Run `python3 build_wiki.py` to generate a note with Claude.
3. Verify its title, arXiv ID, links, claims, and every benchmark number against the paper.
4. Add useful links from `wiki/Home.md` or `wiki/000 Index.md`.
5. Run `python3 build.py` and inspect the note in the local site.

To process one PDF:

```bash
python3 build_wiki.py UniAD.pdf
```

Credentials are optional for building the static site but required for LLM ingestion:

```bash
cp .env.example .env
# Fill in your own values; never commit .env.
```

## Research agent

```bash
python3 agent.py topic "occupancy prediction"
python3 agent.py daily
python3 agent.py citations
python3 agent.py conference
python3 agent.py update-citations
python3 agent.py audit-citations
```

The relevance filter favors direct autonomous-driving contributions, recognized driving benchmarks, reusable methods, closed-loop evaluation, and public code or data. Content scoring below 7/10 is skipped.

Discovery covers `cs.CV`, `cs.RO`, `cs.AI`, and `cs.LG`, plus CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ICRA, IROS, RSS, CoRL, IV, and ITSC.

LLM-driven modes create local commits only after adding content. Use `--dry-run` to preview, `--no-push` to retain the default local-only behavior, or `--push` only when you explicitly want to publish. Citation updates run monthly through GitHub Actions.

## Publish as a new GitHub repository

Create an **empty** GitHub repository named `my-autonomous-driving-wiki` without a README, license, or `.gitignore`. Then run from this directory:

```bash
git add .
git commit -m "Initial autonomous driving research wiki"
git remote add origin https://github.com/YOUR_USERNAME/my-autonomous-driving-wiki.git
git push -u origin main
```

In GitHub, open **Settings → Pages** and select **GitHub Actions** as the source. The deployment workflow publishes `docs/` after validation passes.

## Technology

- Obsidian-compatible Markdown and YAML
- Python Markdown and PyYAML
- Vanilla HTML, CSS, and JavaScript
- D3.js and KaTeX
- Claude API for optional note generation and discovery
- arXiv and Semantic Scholar APIs
- GitHub Pages and GitHub Actions

Wiki notes are original research summaries for education. Papers remain linked to their original sources.
