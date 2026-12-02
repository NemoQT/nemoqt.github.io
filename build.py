"""Build the portfolio site: wraps each page in _src/pages with _src/layout.html.

Usage:  python build.py          (stdlib only; writes index.html files next to this script)
Page files start with a small header block, then a line '---', then HTML:
    title: Page title
    description: One sentence for search results
    path: /work/example/
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
LAYOUT = (ROOT / "_src" / "layout.html").read_text(encoding="utf-8")


def build_page(src: Path) -> Path:
    head, body = src.read_text(encoding="utf-8").split("\n---\n", 1)
    meta = dict(line.split(":", 1) for line in head.strip().splitlines())
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    path = meta["path"]
    if path == "/404.html":
        root = "/"  # served for any missing URL, so links must be absolute
    else:
        depth = path.strip("/").count("/") + 1 if path.strip("/") else 0
        root = "../" * depth or "./"
    html = LAYOUT
    for key, value in {
        "title": meta["title"], "description": meta["description"], "path": path,
        "nav_work": ' aria-current="page"' if path.startswith("/work/") else "",
    }.items():
        html = html.replace("{{" + key + "}}", value)
    body = re.sub(r"<!--#svg ([\w-]+) -->",
                  lambda m: (ROOT / "_src" / "diagrams" / f"{m.group(1)}.svg").read_text(encoding="utf-8").strip(), body)
    html = html.replace("{{content}}", body.strip()).replace("{{root}}", root)
    if path == "/404.html":
        out = ROOT / "404.html"
    elif path.strip("/"):
        out = ROOT / path.strip("/") / "index.html"
    else:
        out = ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8", newline="\n")
    return out


if __name__ == "__main__":
    for page in sorted((ROOT / "_src" / "pages").rglob("*.html")):
        print("built", build_page(page).relative_to(ROOT))
