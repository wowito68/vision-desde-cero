"""Generate Just the Docs pages from the Markdown snapshots in notion/."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = json.loads((ROOT / "course_pages.json").read_text(encoding="utf-8"))


def line_kind(line):
    if not line.strip():
        return "blank"
    if line.startswith("|"):
        return "table"
    if re.match(r"^\s*(?:[-*+] |\d+\. )", line):
        return "list"
    if line.startswith("<"):
        return "html"
    return "text"


def for_kramdown(markdown):
    """Adapt Notion's Markdown to what kramdown (Jekyll) understands.

    Notion writes one paragraph per line and no blank lines between blocks,
    and labels plain code blocks "plain text". kramdown joins lines that are
    not separated by a blank line and ignores a code fence whose label has a
    space, so code and formulas showed up as loose text. This keeps every
    block's content as it is and only adds the blank lines between blocks.
    Formulas go in $$ blocks and are drawn by KaTeX (_includes/head_custom.html).
    """
    out, previous, closing = [], "blank", None
    for line in markdown.split("\n"):
        if closing:
            out.append(line)
            if line.strip() == closing:
                closing, previous = None, "block"
            continue
        if line.startswith("```") or line.strip() == "$$":
            if previous != "blank":
                out.append("")
            if line.strip() == "```plain text":
                line = "```text"
            out.append(line)
            closing = "```" if line.startswith("```") else "$$"
            previous = "block"
            continue
        kind = line_kind(line)
        if (kind != "blank" and previous != "blank"
                and not (kind == previous and kind in ("list", "table", "html"))):
            out.append("")
        out.append(line)
        previous = kind
    return "\n".join(out)

for page in PAGES:
    source = ROOT / page["source"]
    target = ROOT / page["target"]
    content = for_kramdown(source.read_text(encoding="utf-8").strip())

    if page["permalink"] == "/":
        content += '\n\n[Comenzar por matemáticas]({{ "/matematicas/" | relative_url }})\n'
    elif page["permalink"] == "/matematicas/":
        content += '\n\n[Ir a la primera clase]({{ "/matematicas/numeros-variables-y-funciones/" | relative_url }})\n'

    front = [
        "---",
        f"title: {json.dumps(page['title'], ensure_ascii=False)}",
        f"layout: {'home' if page['permalink'] == '/' else 'default'}",
        f"nav_order: {page['order']}",
        f"permalink: {page['permalink']}",
    ]
    if page["parent"]:
        front.append(f"parent: {json.dumps(page['parent'], ensure_ascii=False)}")
    front.extend(["---", ""])

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(front) + content + "\n", encoding="utf-8")
    print(target.relative_to(ROOT))
