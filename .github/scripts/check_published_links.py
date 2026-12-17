"""Check that every file reachable from the published entry point exists.

Agents start at the guest skill (ENTRY) and follow its references: relative Markdown links,
and for a SKILL.md the `metadata.references` frontmatter list (references/<name>.md). Starting
there, follow every reference recursively and fail if a target is missing.

Run from the repo root:
  python .github/scripts/check_published_links.py                # against the working tree
  python .github/scripts/check_published_links.py --base-url URL # against the published copy,
      e.g. https://static.chilipiper.com/mcp-assets
"""

import argparse
import posixpath
import re
import sys
import urllib.error
import urllib.request

import yaml

ENTRY = "plugins/chili-piper-skills/skills/chili-piper-guest/SKILL.md"

# [text](target) and [text](target "title"); images too.
LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
# Fenced code blocks can hold example links that are not real links.
FENCE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)
EXTERNAL = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:|^//")


def relative_targets(path: str, text: str) -> list[str]:
    targets = []
    for raw in LINK.findall(FENCE.sub("", text)):
        if EXTERNAL.match(raw) or raw.startswith("#"):
            continue
        target = raw.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
        targets.append(resolved)
    return targets


def frontmatter_references(path: str, text: str) -> list[str]:
    if posixpath.basename(path) != "SKILL.md" or not text.startswith("---"):
        return []
    try:
        meta = yaml.safe_load(text.split("---", 2)[1]) or {}
    except yaml.YAMLError:
        return []
    names = (meta.get("metadata") or {}).get("references") or []
    return [posixpath.join(posixpath.dirname(path), "references", f"{name}.md") for name in names]


def read_tree(path: str) -> str | None:
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (FileNotFoundError, IsADirectoryError, NotADirectoryError):
        return None


def read_url(base_url: str):
    def read(path: str) -> str | None:
        url = f"{base_url.rstrip('/')}/{path}"
        request = urllib.request.Request(url, headers={"User-Agent": "mcp-assets-link-check"})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError:
            return None

    return read


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", help="check the published copy at this URL instead of the tree")
    args = parser.parse_args()
    read = read_url(args.base_url) if args.base_url else read_tree

    seen: set[str] = set()
    missing: list[tuple[str, str]] = []
    queue: list[tuple[str, str]] = [(ENTRY, "(entry point)")]
    while queue:
        path, source = queue.pop()
        if path in seen:
            continue
        seen.add(path)
        if path.startswith("../") or path == "..":
            missing.append((path, f"{source} (outside the repo)"))
            continue
        text = read(path)
        if text is None:
            missing.append((path, source))
            continue
        if path.endswith(".md"):
            targets = relative_targets(path, text) + frontmatter_references(path, text)
            queue.extend((target, path) for target in targets)

    where = args.base_url or "the working tree"
    if missing:
        for path, source in sorted(missing):
            print(f"MISSING {path}  (linked from {source})")
        print(f"{len(missing)} of {len(seen)} reachable files are missing in {where}.")
        return 1
    print(f"OK: {len(seen)} files reachable from {ENTRY} exist in {where}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
