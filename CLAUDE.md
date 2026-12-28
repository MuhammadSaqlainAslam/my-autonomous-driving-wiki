# CLAUDE.md

## Project

An independent Obsidian-based autonomous-driving research wiki. Content covers perception, sensor fusion, prediction, planning, end-to-end driving, world models, VLM/VLA systems, simulation, datasets, and safety. Writing is intuition-first with concrete driving examples and source-verified numbers.

## Structure

- `wiki/Home.md`: reading paths and system map
- `wiki/000 Index.md`: complete index
- `wiki/*.md`: papers, concepts, datasets, benchmarks, simulators, and systems
- `raw/`: source PDFs
- `build.py`: deterministic Markdown → `docs/notes.json` compiler
- `build_wiki.py`: optional Claude PDF → note converter
- `agent.py`: research discovery and citation maintenance
- `docs/`: static site; generated JSON is committed

## Metadata

Supported note types: `paper`, `concept`, `dataset`, `benchmark`, `simulator`, `system`, `reference`, `navigation`.

Paper frontmatter should include `theme`, `task`, `modalities`, `datasets`, `arxiv`, `year`, `venue`, `tags`, and `tldr`. Keep theme values aligned with `THEME_ORDER` in `docs/index.html` and category maps in `docs/graph.html`.

## Content rules

Explain the driving problem and pipeline before equations. Include sensor inputs, outputs, evaluation protocol, and failure cases. Verify arXiv IDs and numerical claims against the source. Do not invent citations, benchmark values, code URLs, or implementation details. Every `[[Wikilink]]` should resolve to a note filename.

## Commands

```bash
python3 -m pip install -r requirements.txt
python3 build.py
python3 -m unittest discover -s tests -v
node --test tests/*.test.mjs
python3 -m http.server 8000
```

After any content change, run `build.py` and inspect the affected article. After site changes, run all Python and JavaScript tests. Credentials belong in `.env`, never tracked files.
