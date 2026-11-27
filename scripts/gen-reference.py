#!/usr/bin/env python3
"""Generate skills/lanachat/reference/tools-by-family.md from the live OpenAPI (stdlib only).

Usage: python3 -I scripts/gen-reference.py [--file openapi.json]
"""
import collections
import json
import pathlib
import sys
import urllib.request

URL = "https://api.lanachat.ai/api/v1/openapi.json"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "skills" / "lanachat" / "reference" / "tools-by-family.md"


def main(argv):
    if "--file" in argv:
        spec = json.loads(pathlib.Path(argv[argv.index("--file") + 1]).read_text())
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "lanachat-skill-gen"})
        with urllib.request.urlopen(req, timeout=30) as r:
            spec = json.loads(r.read())
    fam = collections.defaultdict(list)
    for path, item in spec["paths"].items():
        name = path.rsplit("/", 1)[-1]
        desc = (item.get("post") or {}).get("description", "").strip().split(". ")[0].rstrip(".")
        parts = name.split("_")
        rest = [p for p in parts[1:] if p != "workspace"]
        key = rest[0] if rest else "general"
        fam[key].append((name, desc))
    small = {k for k, v in fam.items() if len(v) < 3}
    merged = collections.defaultdict(list)
    for k, v in fam.items():
        merged["other" if k in small else k].extend(v)
    lines = [
        "# LanaChat tools by family",
        "",
        f"Generated from {URL} ({len(spec['paths'])} tools). Do not edit by hand: run `python3 -I scripts/gen-reference.py`.",
        "Grouping is by the main noun in the tool name. Call tools through the MCP server (or `POST /api/v1/tools/<name>`).",
        "",
    ]
    for k in sorted(merged, key=lambda x: (x == "other", x)):
        lines.append(f"## {k} ({len(merged[k])})")
        lines.append("")
        for name, desc in sorted(merged[k]):
            lines.append(f"- `{name}`: {desc}")
        lines.append("")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT} ({len(spec['paths'])} tools, {len(merged)} families)")


if __name__ == "__main__":
    main(sys.argv[1:])
