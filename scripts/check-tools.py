#!/usr/bin/env python3
"""Check that every tool name cited in the skill exists in the live OpenAPI.

Stdlib only. Usage:
    python3 -I scripts/check-tools.py            # fetch the live OpenAPI (GET, no token)
    python3 -I scripts/check-tools.py --file openapi.json
Exit code 0 = all cited tools exist, 1 = unknown tool, 2 = cannot read the OpenAPI.
"""
import json
import pathlib
import re
import sys
import urllib.request

URL = "https://api.lanachat.ai/api/v1/openapi.json"
ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [ROOT / "skills" / "lanachat" / "SKILL.md"]
# MCP prompts and the two search-mode tools are not REST tools.
NOT_TOOLS = {
    "connect_telegram_account", "fill_creator_sheet", "create_sales_script",
    "weekly_sales", "safety_alerts", "prepare_vault",
    "search_tools", "execute_tool",
}
# Field and status names that are not tools (reviewed by hand).
FIELDS = {"pending_approval", "request_id", "replies_blocked_by", "next_step", "assign_licence"}


def load(argv):
    if "--file" in argv:
        return json.loads(pathlib.Path(argv[argv.index("--file") + 1]).read_text())
    req = urllib.request.Request(URL, headers={"User-Agent": "lanachat-skill-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def main(argv):
    try:
        spec = load(argv)
    except Exception as e:  # network or parse problem
        print(f"cannot read OpenAPI: {e}")
        return 2
    tools = {p.rsplit("/", 1)[-1] for p in spec["paths"]}
    verbs = {t.split("_", 1)[0] for t in tools}
    bad = []
    unclassified = []
    seen = set()
    for f in FILES:
        for tok in re.findall(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`", f.read_text()):
            if tok in NOT_TOOLS or tok in FIELDS:
                continue
            if tok.split("_", 1)[0] not in verbs:
                unclassified.append((f.name, tok))
                continue
            seen.add(tok)
            if tok not in tools:
                bad.append((f.name, tok))
    for name, tok in bad:
        print(f"UNKNOWN TOOL in {name}: {tok}")
    for name, tok in unclassified:
        print(f"WARNING not checked (first word is not a known tool verb) in {name}: {tok}")
    print(f"{len(seen)} tool names cited, {len(tools)} tools in OpenAPI, {len(bad)} unknown")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
