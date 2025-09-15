import re
import json
from pathlib import Path
from collections import Counter
from rich import print
from rich.table import Table

def load_terms(path):
    text = Path(path).read_text(encoding="utf-8").lower()
    # split on commas or newlines; trim
    terms = [t.strip() for t in re.split(r"[\n,]+", text) if t.strip()]
    return list(dict.fromkeys(terms))  # de-duplicate, keep order

def tokenize(text):
    # basic tokens; good enough for <1h build
    return re.findall(r"[a-zA-Z][a-zA-Z0-9_+#.-]*", text.lower())

def score(job_text, terms):
    tokens = tokenize(job_text)
    counts = Counter(tokens)
    hits = {t: counts.get(t, 0) for t in terms if counts.get(t, 0) > 0}
    misses = [t for t in terms if t not in hits]
    coverage = len(hits) / max(len(terms), 1)
    return hits, misses, coverage

def pretty(hits, misses, coverage):
    table = Table(title=f"Keyword coverage: {coverage:.0%}")
    table.add_column("Matched")
    table.add_column("Count", justify="right")
    for k, v in sorted(hits.items(), key=lambda kv: (-kv[1], kv[0])):
        table.add_row(k, str(v))
    print(table)
    if misses:
        print("[bold red]Missing:[/]", ", ".join(misses))

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Match CV keywords to a job description")
    p.add_argument("--cv", default="examples/cv_keywords.txt", help="path to CV keywords")
    p.add_argument("--jd", default="examples/job_description.txt", help="path to job description text")
    p.add_argument("--json", action="store_true", help="output JSON")
    args = p.parse_args()

    terms = load_terms(args.cv)
    job_text = Path(args.jd).read_text(encoding="utf-8")
    hits, misses, coverage = score(job_text, terms)

    if args.json:
        print(json.dumps({"hits": hits, "misses": misses, "coverage": coverage}, indent=2))
    else:
        pretty(hits, misses, coverage)
