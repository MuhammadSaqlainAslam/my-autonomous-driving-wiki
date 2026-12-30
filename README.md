# HHRI-AI Autonomous Driving Wiki

> Autonomous driving research knowledge base — papers, systems, datasets, benchmarks, concepts & intuitions
> Designed by Artificial Intelligence Research Center, Hon Hai Research Institute

🏛️ **Institute:** https://hhri.foxconn.com/en
🌐 **Live Demo:** https://MuhammadSaqlainAslam.github.io/my-autonomous-driving-wiki
🧬 **Wiki engine:** https://github.com/MuhammadSaqlainAslam/my-llm-wiki

[![Wiki Notes](https://img.shields.io/badge/dynamic/json?url=https://MuhammadSaqlainAslam.github.io/my-autonomous-driving-wiki/notes.json&query=$.length&label=wiki+notes&color=7c3aed&style=flat&cacheSeconds=30)](https://MuhammadSaqlainAslam.github.io/my-autonomous-driving-wiki)
![GitHub last commit](https://img.shields.io/github/last-commit/MuhammadSaqlainAslam/my-autonomous-driving-wiki?color=7c3aed&style=flat)
![GitHub repo size](https://img.shields.io/github/repo-size/MuhammadSaqlainAslam/my-autonomous-driving-wiki?color=0d9488&style=flat)
![License](https://img.shields.io/badge/license-MIT-green?style=flat)
![Live Demo](https://img.shields.io/badge/live-demo-brightgreen?style=flat&logo=github)

---

## Overview

This is an independent autonomous-driving knowledge base built from academic papers, technical reports, datasets, benchmarks, and concept glossaries. Notes use Obsidian-compatible Markdown with YAML frontmatter and `[[wikilinks]]`, creating a navigable graph across the complete driving stack:

```text
Sensors → Perception → Prediction → Planning → Control
                    ↘ Simulation / Evaluation / Safety ↙
```

The writing philosophy is intuition-first: begin with the concrete driving problem, explain the system before the mathematics, identify inputs and outputs, and connect benchmark results to their dataset, split, metric, and evaluation protocol.

The site provides full-text search, theme navigation, timelines, reading progress, backlinks, driving-specific paper comparisons, a Citation Explorer, and an interactive D3 knowledge graph. A research agent discovers new work from arXiv, GitHub, research blogs, and major robotics, vision, and machine-learning conferences.

---

## 🌐 Live Web Demo Features

### Browse and Search

- Full-text search across titles, tags, summaries, and note bodies
- Papers-only, all-notes, and full-text search modes
- Multi-tag filtering and title/year/citation sorting
- Theme navigation across the autonomous-driving stack
- Permanent article URLs such as `note.html?id=UniAD`
- Responsive desktop and mobile layouts with keyboard-accessible cards and evidence
- Collapsible filters, reading progress, and goal-based research paths
- Shareable URLs for search and filter views
- CSV and BibTeX exports plus per-paper citation copying
- Structured driving-pipeline view alongside the citation graph
- System, dark, and light appearance modes

### Knowledge Graph

- Interactive D3.js force-directed graph
- Nodes sized by citation count or wiki backlinks
- Colors assigned by driving theme
- Paper, concept, dataset, benchmark, simulator, system, and reference filters
- Focused and full-graph modes
- Clickable notes, arXiv links, tooltips, zoom, and pan controls

### Driving-Specific Paper Comparison

Select two or three papers to compare:

- Core innovation
- Driving task
- Input sensors
- Architecture and pipeline
- Datasets
- Evaluation protocol
- Reported results
- Runtime and latency
- Limitations and failure cases
- Publication year and citations

### Citation Explorer

- Citation counts sourced from Semantic Scholar
- Ranked papers and citation bars
- Links to original arXiv sources
- Related notes resolved through wikilinks
- Monthly deterministic citation refresh through GitHub Actions

A citation count of zero means that the first citation refresh has not run yet.

### Benchmark Leaderboard and Driving Filters

- `leaderboard.html` ranks reported results per benchmark, split, metric and protocol, respecting whether higher or lower is better
- Optional note frontmatter feeds it: `eval_protocol: open-loop|closed-loop|both|offline` and a `results:` list
  (`benchmark`, `split`, `metric`, `value`, `unit`, `direction`, `protocol`, `backbone`, `evidence`, `source`); `build.py` validates entries, rejects malformed or non-finite values, and writes `docs/results.json`
- `python3 agent.py extract-results [Note Title]` proposes results from each paper's PDF, then requires quoted result and context passages plus an own-method anchor. Percentages become ratios; automatic rows remain marked for human review
- Rankings default to one benchmark, split, metric, protocol, and unit. Evidence quotations are available in the table
- Browse view adds facet filters for modality, dataset, theme, task, evaluation protocol, and public code

### Reading Progress and Timeline

- Unread, Reading, and Done states saved locally in the browser
- Reading-progress filters and completion bar
- Chronological timeline beginning with the foundational driving datasets and systems
- Persistent browsing preferences without an account

---

## 📚 Wiki Contents

The vault contains **81 notes**:

- **52 papers, datasets, benchmarks, and systems**
- **26 concept and glossary notes**
- **3 navigation and citation-reference notes**

### Perception and Sensor Fusion

| Work | Year | Focus | Source |
|---|---:|---|---|
| PointPillars | 2019 | LiDAR 3D detection | [arXiv:1812.05784](https://arxiv.org/abs/1812.05784) |
| CenterPoint | 2020 | Center-based detection and tracking | [arXiv:2006.11275](https://arxiv.org/abs/2006.11275) |
| DETR3D | 2021 | Camera-only 3D detection | [arXiv:2110.06922](https://arxiv.org/abs/2110.06922) |
| BEVFormer | 2022 | Spatial-temporal BEV representation | [arXiv:2203.17270](https://arxiv.org/abs/2203.17270) |
| BEVFusion | 2022 | Camera-LiDAR BEV fusion | [arXiv:2205.13542](https://arxiv.org/abs/2205.13542) |
| SurroundOcc | 2023 | Multi-camera semantic occupancy | [arXiv:2303.09551](https://arxiv.org/abs/2303.09551) |

### Prediction and Planning

| Work | Year | Focus | Source |
|---|---:|---|---|
| Wayformer | 2022 | Motion forecasting with attention | [arXiv:2207.05844](https://arxiv.org/abs/2207.05844) |
| Motion Transformer | 2022 | Multimodal motion prediction | [arXiv:2209.13508](https://arxiv.org/abs/2209.13508) |
| GameFormer | 2023 | Interaction-aware joint prediction | [arXiv:2303.05760](https://arxiv.org/abs/2303.05760) |
| PDM | 2023 | Closed-loop trajectory planning | [arXiv:2306.07962](https://arxiv.org/abs/2306.07962) |

### End-to-End Driving

| Work | Year | Focus | Source |
|---|---:|---|---|
| ChauffeurNet | 2018 | Imitation with synthesized perturbations | [arXiv:1812.03079](https://arxiv.org/abs/1812.03079) |
| Learning from All Vehicles | 2022 | Multi-vehicle expert supervision | [arXiv:2203.11934](https://arxiv.org/abs/2203.11934) |
| UniAD | 2022 | Planning-oriented unified driving | [arXiv:2212.10156](https://arxiv.org/abs/2212.10156) |
| VAD | 2023 | Vectorized end-to-end driving | [arXiv:2303.12077](https://arxiv.org/abs/2303.12077) |

### Simulation, Datasets, and Benchmarks

| Work | Year | Focus | Source |
|---|---:|---|---|
| CARLA | 2017 | Open urban driving simulator | [arXiv:1711.03938](https://arxiv.org/abs/1711.03938) |
| nuScenes | 2019 | Multimodal driving dataset | [arXiv:1903.11027](https://arxiv.org/abs/1903.11027) |
| Waymo Open Dataset | 2019 | Large-scale camera-LiDAR dataset | [arXiv:1912.04838](https://arxiv.org/abs/1912.04838) |
| nuPlan | 2021 | Closed-loop planning benchmark | [arXiv:2106.11810](https://arxiv.org/abs/2106.11810) |
| NAVSIM | 2024 | Non-reactive pseudo-closed-loop evaluation | [arXiv:2406.15349](https://arxiv.org/abs/2406.15349) |

### World Models and Language-Based Driving

| Work | Year | Focus | Source |
|---|---:|---|---|
| GAIA-1 | 2023 | Generative driving world model | [arXiv:2309.17080](https://arxiv.org/abs/2309.17080) |
| DriveDreamer | 2023 | Controllable driving-video generation | [arXiv:2309.09777](https://arxiv.org/abs/2309.09777) |
| DriveLM | 2023 | Graph-structured driving reasoning | [arXiv:2312.14150](https://arxiv.org/abs/2312.14150) |
| EMMA | 2024 | End-to-end multimodal driving model | [arXiv:2410.23262](https://arxiv.org/abs/2410.23262) |

### Additional Influential Works

- **Perception:** [PV-RCNN](https://arxiv.org/abs/1912.13192), [StreamPETR](https://arxiv.org/abs/2303.11926), [OpenOccupancy](https://arxiv.org/abs/2303.03991), [BEVerse](https://arxiv.org/abs/2205.09743)
- **Prediction:** [VectorNet](https://arxiv.org/abs/2005.04259), [QCNeXt](https://arxiv.org/abs/2306.10508)
- **End-to-end driving:** [TransFuser](https://arxiv.org/abs/2104.09224), [ST-P3](https://arxiv.org/abs/2207.07601), [VADv2](https://arxiv.org/abs/2402.13243), [DiffusionDrive](https://arxiv.org/abs/2411.15139)
- **Online maps:** [HDMapNet](https://arxiv.org/abs/2107.06307), [MapTR](https://arxiv.org/abs/2208.14437)
- **World models and driving language:** [Drive-WM](https://arxiv.org/abs/2311.17918), [Vista](https://arxiv.org/abs/2405.17398), [DriveGPT4](https://arxiv.org/abs/2310.01412), [LingoQA](https://arxiv.org/abs/2312.14115)
- **Datasets and closed-loop evaluation:** [Argoverse 2](https://arxiv.org/abs/2301.00493), [Bench2Drive](https://arxiv.org/abs/2406.03877), and the [KITTI benchmark](https://www.cvlibs.net/datasets/kitti/)

### Latest Additions

- **Prediction and simulation:** [QCNet](https://openaccess.thecvf.com/content/CVPR2023/papers/Zhou_Query-Centric_Trajectory_Prediction_CVPR_2023_paper.pdf), [BehaviorGPT](https://arxiv.org/abs/2405.17372), [ModeSeq](https://arxiv.org/abs/2411.11911), [NDPNet](https://openaccess.thecvf.com/content/CVPR2026/papers/Hu_Perceiving_the_Near_Reasoning_the_Distant_Coherent_Long-Horizon_Trajectory_Prediction_CVPR_2026_paper.pdf)
- **Security:** [Physical Trajectory Prediction Attack](https://www.usenix.org/system/files/usenixsecurity24-lou.pdf), [Map Construction Physical Attacks](https://arxiv.org/abs/2509.06071)
- **Stereo perception:** [GREAT](https://arxiv.org/abs/2509.15891), [GREATEN](https://arxiv.org/abs/2604.09142)
- **Maps and scene reconstruction:** [SATMapTR](https://arxiv.org/abs/2512.11319), [Robust 4D Driving Scene Reconstruction](https://arxiv.org/abs/2607.12214)
- [QCNeXt](https://arxiv.org/abs/2306.10508) was already included and now links explicitly to QCNet

### Concept Glossary

Concept notes cover:

- **Geometry:** coordinate frames, camera geometry, calibration, ego motion
- **Perception:** 3D detection, BEV, LiDAR, occupancy, sensor and temporal fusion
- **Prediction:** tracking, trajectory prediction, multimodal prediction
- **Planning:** trajectory planning, vehicle dynamics, collision rate
- **Evaluation:** open-loop and closed-loop evaluation, scenario generation, simulation-to-reality gap
- **Learning:** imitation learning, covariate shift, end-to-end driving
- **Emerging systems:** world models and vision-language-action models

---

## Reading Paths

`wiki/Home.md` provides guided paths for:

1. Modern BEV perception
2. Prediction and planning
3. End-to-end driving
4. World models and language-based driving
5. Datasets and evaluation
6. Online maps and vectorized scenes
7. Closed-loop driving and safety
8. Adversarial robustness and physical security

Each path connects concepts to the papers and systems that use them.

---

## Repository Structure

```text
my-autonomous-driving-wiki/
├── wiki/                          # Obsidian-compatible Markdown vault
│   ├── Home.md                    # Concept map and reading paths
│   ├── 000 Index.md               # Full content index
│   ├── Citation Map.md            # Source links and citation conventions
│   └── *.md                       # Papers, concepts, datasets, and systems
├── raw/                           # Local source PDFs; gitignored
├── docs/                          # Static website
│   ├── index.html                 # Browse, search, compare, citations
│   ├── graph.html                 # D3 knowledge graph
│   ├── pipeline.html              # Structured driving-stack explorer
│   ├── leaderboard.html           # Evidence-linked benchmark rankings
│   ├── note.html                  # Permanent article pages
│   ├── notes.json                 # Generated structured note data
│   └── meta.json                  # Generated update metadata
├── build.py                       # Markdown → docs/notes.json compiler
├── build_wiki.py                  # PDF → note using Claude
├── agent.py                       # Research and citation agent
├── agent_log.json                 # Agent activity log
├── requirements.txt               # Python dependencies
├── tests/                         # Python and JavaScript tests
├── skills/wiki-agent/             # Wiki maintenance skill
├── .claude/commands/              # Agent slash commands
├── .github/workflows/             # Validation, deployment, citations
└── README.md
```

---

## Content Workflow

```text
Source PDFs in raw/
      ↓
build_wiki.py — Claude extracts and summarizes
      ↓
wiki/*.md — structured, cross-linked notes
      ↓
Human verification of sources, links, and reported results
      ↓
build.py — Markdown → docs/notes.json
      ↓
Python and JavaScript validation
      ↓
GitHub Actions → gh-pages branch
      ↓
GitHub Pages live demo
```

---

## Note Format

Paper metadata supports driving-specific search and comparison:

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

Supported note types:

- `paper`
- `concept`
- `dataset`
- `benchmark`
- `simulator`
- `system`
- `reference`
- `navigation`

Each paper note covers the driving problem, inputs and outputs, architecture intuition, mechanism, training and evaluation, reported results, limitations, and related concepts. Starter notes link to the original paper for exact benchmark tables rather than copying results without their experimental context.

---

## Setup

Python 3.10+ and Node.js 20+ are recommended.

```bash
python3 -m pip install -r requirements.txt
python3 build.py
```

`build.py` requires only PyYAML and Markdown. The optional LLM-powered ingestion scripts also require Anthropic and PyMuPDF.

### Credentials and Repository Safety

Credentials are required only for LLM-powered ingestion. They are not needed to build, test, browse, or deploy the static site.

```bash
cp .env.example .env
# Enter your own local values in .env.
```

Security rules:

- Never commit `.env`, API keys, GitHub PATs, passwords, or tokens.
- `.env` is gitignored; `.env.example` contains placeholders only.
- Do not place credentials in Git remote URLs, workflow files, notes, logs, or screenshots.
- Use a local credential manager or GitHub CLI for Git authentication.
- GitHub Actions should use its built-in `${{ secrets.GITHUB_TOKEN }}` or explicitly configured repository secrets.
- If a credential is exposed, revoke or rotate it immediately.

---

## Run Locally

```bash
python3 -m http.server 8000
```

Open:

- **Browse:** http://localhost:8000/docs/index.html
- **Knowledge graph:** http://localhost:8000/docs/graph.html
- **Example article:** http://localhost:8000/docs/note.html?id=UniAD

Serve through HTTP instead of opening the HTML files directly so the browser can fetch `notes.json` without local-file CORS restrictions.

---

## Validation

```bash
python3 -m unittest discover -s tests -v
node --test tests/browse_state.test.mjs tests/ui_controls.test.mjs tests/note_page.test.mjs tests/graph_controls.test.mjs tests/leaderboard.test.mjs tests/ux_features.test.mjs
python3 build.py
git diff --exit-code
```

The build warns about unresolved wikilinks. GitHub Actions runs the same validation before deployment.

---

## How to Add a New Paper

1. Download the source PDF into `raw/`.
2. Run the note converter:

   ```bash
   python3 build_wiki.py UniAD.pdf
   ```

3. Verify the title, arXiv ID, authors, claims, repositories, and benchmark numbers against the source.
4. Add relevant wikilinks and update `wiki/Home.md` or `wiki/000 Index.md` when appropriate.
5. Rebuild and validate:

   ```bash
   python3 build.py
   python3 -m unittest discover -s tests -v
   node --test tests/*.test.mjs
   ```

6. Review the generated note in the local site before committing.

---

## Agentic Ingestion

### Topic Search

```bash
python3 agent.py topic "occupancy prediction"
```

Searches arXiv, GitHub, and blogs for a requested topic. Candidates must score at least 7/10 for relevance.

### Daily Monitor

```bash
python3 agent.py daily
```

Sweeps recent arXiv papers and watched GitHub repositories.

### Citation Tracking

```bash
python3 agent.py citations
```

Finds highly cited work citing selected foundational driving papers.

### Conference Review

```bash
python3 agent.py conference
```

Produces a report-only candidate list from CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ICRA, IROS, RSS, CoRL, IV, and ITSC.

### Update Citation Counts

```bash
python3 agent.py update-citations
```

Deterministically refreshes Semantic Scholar citation counts without an LLM. The monthly workflow runs this command automatically.

### Audit Citation Metadata

```bash
python3 agent.py audit-citations
```

Checks cited-paper arXiv IDs and titles for mismatches. This mode is report-only.

### Git Safety

LLM-driven modes commit locally only after adding content:

```bash
python3 agent.py daily --dry-run   # Preview without writes
python3 agent.py daily --no-push   # Local commit only
python3 agent.py daily --push      # Explicitly publish
```

Review generated content and commits before publishing.

---

## Sources Monitored

| Source | Coverage | Access |
|---|---|---|
| arXiv | `cs.CV`, `cs.RO`, `cs.AI`, `cs.LG` | Free API |
| Semantic Scholar | Citation counts and citing papers | Free API |
| GitHub | UniAD, DriveLM, CARLA, nuScenes, Waymo, related projects | Free API |
| Research blogs | Waymo, Wayve, Waabi, NVIDIA | Web fetch |
| Conferences | Vision, robotics, ML, and intelligent-vehicle venues | arXiv metadata |

---

## Tech Stack

| Component | Tool |
|---|---|
| Knowledge base | Obsidian-compatible Markdown and YAML |
| Static-site compiler | Python, Python Markdown, PyYAML |
| Frontend | Vanilla HTML, CSS, JavaScript |
| Knowledge graph | D3.js v7 |
| Mathematics | KaTeX |
| Note generation | Claude API |
| PDF extraction | PyMuPDF |
| Discovery | arXiv, GitHub, research blogs |
| Citation data | Semantic Scholar |
| Validation | Python unittest and Node.js test runner |
| Hosting | GitHub Pages |
| Automation | GitHub Actions |

---

## 🏛️ Institution

Designed by the **Artificial Intelligence Research Center**

[Hon Hai Research Institute](https://hhri.foxconn.com/en)

Wiki notes are original research summaries for research and educational purposes. Papers and datasets remain linked to their original sources.

---

## Author

**Muhammad Saqlain Aslam**
GitHub: https://github.com/MuhammadSaqlainAslam
Repository: https://github.com/MuhammadSaqlainAslam/my-autonomous-driving-wiki
Web Demo: https://MuhammadSaqlainAslam.github.io/my-autonomous-driving-wiki
