#!/usr/bin/env python3
"""Deterministic structural linter for the LLM Wiki."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

REQUIRED_KEYS = {"title", "type", "status", "created", "updated", "sources", "related"}
VALID_TYPES = {"source", "project", "concept", "entity", "synthesis"}
VALID_STATUSES = {"seed", "active", "evergreen", "needs-review"}
MAX_LINES = 300

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def parse_simple_frontmatter(text: str) -> tuple[dict[str, object] | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text
    raw_fm = text[4:end].splitlines()
    body = text[end + 5 :]
    data: dict[str, object] = {}
    current_list_key: str | None = None
    for line in raw_fm:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            val = stripped[2:].strip().strip("\"'")
            cast_list = data.setdefault(current_list_key, [])
            if isinstance(cast_list, list):
                cast_list.append(val)
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "" or val == "[]":
                data[key] = []
                current_list_key = key if val == "" else None
            else:
                data[key] = val.strip("\"'")
                current_list_key = None
    return data, body


def extract_local_links(md_text: str, source_file: Path, root: Path) -> list[tuple[str, Path]]:
    results: list[tuple[str, Path]] = []
    # Ignore fenced code blocks when scanning links
    cleaned = re.sub(r"```.*?```", "", md_text, flags=re.DOTALL)
    for match in MD_LINK_RE.finditer(cleaned):
        raw_target = match.group(1).strip().split()[0]
        if raw_target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target_no_anchor = unquote(raw_target.split("#", 1)[0])
        if not target_no_anchor:
            continue
        resolved = (source_file.parent / target_no_anchor).resolve()
        results.append((raw_target, resolved))
    return results


def main() -> int:
    root = Path.cwd().resolve()
    wiki_dir = root / "wiki"
    raw_dir = root / "raw"
    index_file = root / "index.md"
    log_file = root / "log.md"

    errors: list[str] = []
    warnings: list[str] = []

    if not wiki_dir.is_dir():
        errors.append("Missing 'wiki/' directory.")
    if not raw_dir.is_dir():
        errors.append("Missing 'raw/' directory.")
    if not index_file.is_file():
        errors.append("Missing 'index.md' at repository root.")
    if not log_file.is_file():
        errors.append("Missing 'log.md' at repository root.")

    if errors:
        for err in errors:
            print(f"[ERROR] {err}")
        return 1

    wiki_files = sorted(p.resolve() for p in wiki_dir.rglob("*.md"))
    raw_files = sorted(
        p.resolve() for p in raw_dir.rglob("*") if p.is_file() and not p.name.startswith(".")
    )

    inbound_wiki_links: dict[Path, set[Path]] = {p: set() for p in wiki_files}
    cited_raw_files: set[Path] = set()

    # Check index.md links & coverage
    index_text = index_file.read_text(encoding="utf-8")
    indexed_targets: set[Path] = set()
    for raw_target, resolved in extract_local_links(index_text, index_file, root):
        if not resolved.exists():
            errors.append(f"index.md -> broken link '{raw_target}'")
        else:
            indexed_targets.add(resolved)

    for wf in wiki_files:
        rel_wf = wf.relative_to(root)
        if wf not in indexed_targets:
            errors.append(f"{rel_wf}: missing from index.md")

        content = wf.read_text(encoding="utf-8")
        line_count = len(content.splitlines())
        if line_count > MAX_LINES:
            warnings.append(f"{rel_wf}: {line_count} lines (exceeds {MAX_LINES}; consider splitting)")

        fm, body = parse_simple_frontmatter(content)
        if fm is None:
            errors.append(f"{rel_wf}: missing valid YAML frontmatter block")
            continue

        missing_keys = REQUIRED_KEYS - set(fm.keys())
        if missing_keys:
            errors.append(f"{rel_wf}: missing frontmatter keys: {', '.join(sorted(missing_keys))}")

        page_type = fm.get("type")
        if isinstance(page_type, str) and page_type not in VALID_TYPES:
            errors.append(f"{rel_wf}: invalid type '{page_type}' (allowed: {sorted(VALID_TYPES)})")

        status = fm.get("status")
        if isinstance(status, str) and status not in VALID_STATUSES:
            errors.append(
                f"{rel_wf}: invalid status '{status}' (allowed: {sorted(VALID_STATUSES)})"
            )

        sources = fm.get("sources", [])
        if isinstance(sources, list):
            if not sources:
                warnings.append(f"{rel_wf}: 'sources' list in frontmatter is empty")
            for src in sources:
                src_path = (root / str(src)).resolve()
                if not src_path.exists():
                    errors.append(f"{rel_wf}: frontmatter source '{src}' does not exist")
                else:
                    cited_raw_files.add(src_path)

        related = fm.get("related", [])
        if isinstance(related, list):
            for rel_item in related:
                rel_path = (root / str(rel_item)).resolve()
                if not rel_path.exists():
                    errors.append(f"{rel_wf}: frontmatter related '{rel_item}' does not exist")
                elif rel_path in inbound_wiki_links and rel_path != wf:
                    inbound_wiki_links[rel_path].add(wf)

        for raw_target, resolved in extract_local_links(body, wf, root):
            if not resolved.exists():
                errors.append(f"{rel_wf}: broken markdown link '{raw_target}'")
            else:
                if resolved in inbound_wiki_links and resolved != wf:
                    inbound_wiki_links[resolved].add(wf)
                if resolved.is_relative_to(raw_dir):
                    cited_raw_files.add(resolved)

    if len(wiki_files) > 1:
        for wf, callers in inbound_wiki_links.items():
            if not callers:
                warnings.append(f"{wf.relative_to(root)}: orphan page (0 inbound links from wiki/)")

    inbox_dir = raw_dir / "inbox"
    for rf in raw_files:
        if rf not in cited_raw_files:
            if inbox_dir.is_dir() and rf.is_relative_to(inbox_dir):
                warnings.append(f"{rf.relative_to(root)}: inbox item waiting for tab-triage")
            else:
                warnings.append(
                    f"{rf.relative_to(root)}: uningested raw file (not cited by any wiki page)"
                )

    print(
        f"Wiki Audit Summary: {len(wiki_files)} wiki pages, {len(raw_files)} raw files, "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    for err in errors:
        print(f"[ERROR] {err}")
    for warn in warnings:
        print(f"[WARN]  {warn}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
