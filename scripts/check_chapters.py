#!/usr/bin/env python3
"""Check that chapter graphs can be generated completely.

Rules, per graph.yaml: no cycles; every prerequisite is declared in the same
graph; exactly one application (the capstone); every other node leads to it
(the generator silently drops nodes that don't); `tier` is 0 for primitives and
1 + the highest prerequisite tier otherwise; every node has `defines` and
non-empty `en` and `zh` labels.

Usage:
    python scripts/check_chapters.py                       # every public/domains/*/input/graph.yaml
    python scripts/check_chapters.py path/to/graph.yaml ...
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = (("primitives", None), ("concepts", "composed_of"), ("applications", "needs"))


def check(data: dict) -> list[str]:
    errors: list[str] = []
    prereqs: dict[str, list[str]] = {}
    nodes: dict[str, dict] = {}
    for section, key in SECTIONS:
        for name, attrs in (data.get(section) or {}).items():
            if name in nodes:
                errors.append(f"{name}: declared twice")
            nodes[name] = attrs or {}
            prereqs[name] = list(nodes[name].get(key) or []) if key else []
            if key and not prereqs[name]:
                errors.append(f"{name}: no prerequisites in `{key}`")

    for name, attrs in nodes.items():
        if not (attrs.get("defines") or "").strip():
            errors.append(f"{name}: missing `defines`")
        for lang in ("en", "zh"):
            if not (attrs.get("labels") or {}).get(lang):
                errors.append(f"{name}: missing `{lang}` label")
        for p in prereqs[name]:
            if p not in nodes:
                errors.append(f"{name}: undeclared prerequisite {p}")

    # Peel off nodes whose prerequisites are all placed; what remains is on (or behind) a cycle.
    known = {n: [p for p in ps if p in nodes] for n, ps in prereqs.items()}
    tier: dict[str, int] = {}
    while ready := [n for n in known if n not in tier and all(p in tier for p in known[n])]:
        for n in ready:
            tier[n] = 1 + max((tier[p] for p in known[n]), default=-1)
    if cyclic := sorted(set(known) - set(tier)):
        errors.append(f"cycle involving: {', '.join(cyclic)}")
    for n, t in tier.items():
        if nodes[n].get("tier") != t:
            errors.append(f"{n}: tier is {nodes[n].get('tier')}, expected {t}")

    apps = list(data.get("applications") or {})
    if len(apps) != 1:
        errors.append(f"expected exactly one application, found {len(apps)}")
    else:
        reached: set[str] = set()
        stack = [apps[0]]
        while stack:
            n = stack.pop()
            if n not in reached:
                reached.add(n)
                stack.extend(known[n])
        errors += [f"{n}: does not lead to {apps[0]}" for n in nodes if n not in reached]
    return errors


def main() -> int:
    paths = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "public/domains").glob("*/input/graph.yaml"))
    if not paths:
        print("no graph.yaml files found")
        return 1
    failed = False
    for path in paths:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        errors = check(data)
        counts = [len(data.get(s) or {}) for s, _ in SECTIONS]
        edges = sum(len((a or {}).get(k) or []) for s, k in SECTIONS if k for a in (data.get(s) or {}).values())
        print(f"{'FAIL' if errors else 'ok  '} {data.get('domain', path)}: "
              f"{sum(counts)} nodes ({'/'.join(map(str, counts))} P/C/A), {edges} edges")
        for e in errors:
            print(f"       {e}")
        failed |= bool(errors)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
