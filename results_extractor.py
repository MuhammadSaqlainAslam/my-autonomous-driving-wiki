"""Extract verified benchmark results from a paper into a note's frontmatter.

The language model only *proposes* rows. A row is kept only when its quoted
evidence appears verbatim in the paper text and contains the reported number,
so the leaderboard never contains values the paper does not print.
"""
import json
import re
from pathlib import Path

import yaml

PROMPT = """You extract headline benchmark results from an autonomous-driving paper.

Return ONLY a JSON array (no prose, no code fence). Each element:
{"benchmark": "<dataset/benchmark name>", "split": "<val|test|...>", "metric": "<metric name>",
 "value_text": "<the number exactly as printed in the paper>", "direction": "higher|lower",
 "protocol": "open-loop|closed-loop|offline|", "backbone": "<if stated>",
 "evidence": "<a verbatim snippet (<=200 chars) copied from the text that contains value_text>"}

Rules:
- Only the paper's OWN main reported results, not baselines or ablations.
- At most 6 rows. Skip anything not explicitly printed. Never compute or estimate a number.
- direction is "lower" for errors/collision rates/L2, "higher" for accuracy/mAP/NDS/scores.
- If there are no clear headline results, return [].

PAPER TEXT:
"""


def _norm(text):
    return re.sub(r"\s+", " ", str(text)).strip().lower()


def parse_candidates(raw):
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return []
    return [d for d in data if isinstance(d, dict)] if isinstance(data, list) else []


def verify_candidates(candidates, source_text):
    """Keep only rows whose evidence is quoted from the paper and holds the value."""
    source = _norm(source_text)
    kept, rejected = [], []
    for c in candidates:
        evidence = _norm(c.get("evidence", ""))
        value_text = str(c.get("value_text", "")).strip()
        try:
            value = float(value_text.replace(",", "").rstrip("%"))
        except ValueError:
            rejected.append((c, "non-numeric value"))
            continue
        if len(evidence) < 8 or evidence not in source:
            rejected.append((c, "evidence not found in paper text"))
            continue
        if _norm(value_text) not in evidence:
            rejected.append((c, "value missing from evidence"))
            continue
        if not str(c.get("benchmark", "")).strip() or not str(c.get("metric", "")).strip():
            rejected.append((c, "missing benchmark/metric"))
            continue
        kept.append({
            "benchmark": str(c["benchmark"]).strip(),
            "split": str(c.get("split", "")).strip(),
            "metric": str(c["metric"]).strip(),
            "value": value,
            "direction": "lower" if str(c.get("direction", "")).lower() == "lower" else "higher",
            "protocol": str(c.get("protocol", "")).strip().lower(),
            "backbone": str(c.get("backbone", "")).strip(),
            "source": "paper text (auto-extracted, verified quote)",
        })
    return kept, rejected


def write_results(note_path, rows):
    """Insert `results:` (and `eval_protocol:`) into frontmatter. Returns True if written."""
    path = Path(note_path)
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m or not rows or re.search(r"^results:", m.group(1), re.M):
        return False
    protocols = {r["protocol"] for r in rows if r["protocol"] in {"open-loop", "closed-loop"}}
    extra = ""
    if not re.search(r"^eval_protocol:", m.group(1), re.M) and protocols:
        extra += "eval_protocol: " + (next(iter(protocols)) if len(protocols) == 1 else "both") + "\n"
    clean = [{k: v for k, v in r.items() if v != ""} for r in rows]
    block = "results:\n" + "".join("  " + l + "\n" for l in yaml.safe_dump(clean, sort_keys=False, allow_unicode=True).splitlines())
    path.write_text(f"---\n{m.group(1)}\n{extra}{block}---\n{text[m.end():]}", encoding="utf-8")
    return True
