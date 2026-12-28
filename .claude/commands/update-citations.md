---
description: Refresh citation_count for all wiki papers from Semantic Scholar (deterministic, no LLM — auto-commits if any counts changed)
allowed-tools: Bash(python3 agent.py update-citations:*)
---

If the current directory isn't the wiki repo root (no `agent.py` here), find and `cd` into it first.

Run:
```bash
python3 agent.py update-citations
```

Deterministic, no LLM call. Auto-commits locally only if citation_count values actually
changed. Review the commit and push manually, or pass `--push` to publish immediately.

After running, spot-check for implausible values and mismatched arXiv IDs:
```python
import json
notes = json.load(open('docs/notes.json'))
for n in notes:
    if n.get('citation_count', 0) > 100 and n.get('arxiv', '').startswith(('25', '26')):
        print(f"{n['title'][:45]:45} {n['citation_count']:>8,}")
```

> **Git policy:** default is commit-only. Pass `--push` to `agent.py` (or push manually) to publish to `origin/main`.
