---
name: wiki-agent
description: Maintain the Autonomous Driving Wiki with agent.py topic, daily, citations, conference, update-citations, and audit-citations modes.
---

# Autonomous Driving Wiki Agent

Run commands from the repository root. Slash commands in `.claude/commands/` mirror the same modes.

## Setup

```bash
python3 -m pip install -r requirements.txt
cp .env.example .env  # only for LLM-powered modes
```

`build.py` requires PyYAML and Markdown. `agent.py` requires Anthropic; PDF conversion also requires PyMuPDF.

## Modes

```bash
python3 agent.py topic "BEV occupancy prediction"
python3 agent.py daily
python3 agent.py citations
python3 agent.py conference
python3 agent.py update-citations
python3 agent.py audit-citations
```

- `topic`, `daily`, and `citations` use an LLM and may add content.
- `conference` uses an LLM but is report-only.
- `update-citations` is deterministic and refreshes Semantic Scholar counts.
- `audit-citations` is deterministic and report-only.
- Content-ingestion modes commit locally when content changes. They do not push unless `--push` is explicit.
- `--dry-run` previews without content, log, build, or Git writes.

## Relevance scope

Autonomous driving, BEV perception, 3D detection, occupancy, sensor fusion, tracking, online mapping, prediction, planning, end-to-end driving, driving simulation, world models, and driving VLA systems. Require a demonstrated driving task; general robotics or language-only work is out of scope. Acceptance threshold: 7/10.

Conferences: CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ICRA, IROS, RSS, CoRL, IV, ITSC.

## Verification

After content changes:

```bash
python3 build.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.mjs
```

Inspect new notes for source-verified IDs, links, datasets, metrics, and limitations. Check the build output for unresolved wikilinks. Review local commits before pushing.
