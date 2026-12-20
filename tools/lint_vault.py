#!/usr/bin/env python3
"""
Knowledge Library Automated Vault Linter (Zero external dependencies).

Usage:
    python tools/lint_vault.py

Checks:
    1. No stale `Gemini output/` or `Codex output/` references.
    2. All Obsidian wikilinks (`[[...]]` / `![[...]]`) resolve to existing files & heading anchors.
    3. No GitHub-style `[text](#slug)` anchors that fail in Obsidian.
    4. No broken local Markdown links `[text](relative/or/local/path)`.
    5. 100% bilingual `中文/英文` heading format across all markdown notes.
    6. No raw web URLs (`http://` / `https://`) outside `GameDesign/`.
    7. YAML Frontmatter completeness (4-field baseline for domain notes; 11-field schema for Game Archive cards).
    8. No hazardous filenames (leading `.`, trailing `..md`, or `X - X.md` duplicate names in Games/).
    9. Cross-domain link matrix & Game Archive statistics summary.
"""

from collections import Counter, defaultdict
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".obsidian", "tools", "__pycache__"}

GAMES_DIR_REL = "GameDesign/05 游戏档案库 - Game Archive/Games"
REQUIRED_GAME_KEYS = {
    "title_cn",
    "title_en",
    "year",
    "list_source",
    "list_awards",
    "L1_玩法引擎",
    "L1_表达与承载",
    "L1_题材与包装",
    "dev_cost_tier",
    "focus_tier",
    "analysis_status",
}
VALID_ANALYSIS_STATUS = {"已精析", "待深挖", "基础建档"}
VALID_FOCUS_TIER = {"核心垂类", "跨界参考"}
VALID_COST_TIER = {
    "微型独立（1-2人）",
    "小型独立（3-10人）",
    "中型独立（10-30人）",
    "AA级（30人+）",
}
REQUIRED_NOTE_KEYS = {"domain", "type", "status", "tags"}
VALID_NOTE_TYPES = {"index", "concept", "lesson", "misc", "study"}
VALID_NOTE_STATUS = {"done", "draft", "placeholder"}

WIKILINK_RE = re.compile(r"(!?)\[\[([^\[\]]+)\]\]")
MD_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)]+)\)")
URL_RE = re.compile(r"https?://[^\s\)\]>]+")


def strip_code_fences(text: str) -> str:
    lines = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            lines.append(line)
    return "\n".join(lines)


def parse_frontmatter(text: str):
    if not (text.startswith("---\n") or text.startswith("---\r\n")):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm_block = text[4:end]
    data = {}
    for line in fm_block.splitlines():
        m = re.match(r"^([A-Za-z0-9_\u4e00-\u9fff-]+):\s*(.*)$", line.strip())
        if m:
            data[m.group(1)] = m.group(2).strip().strip("\"'")
    return data


def main() -> int:
    all_files_lower = {}
    md_files = []

    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in sorted(fn):
            full = os.path.join(dp, f)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            all_files_lower[rel.lower()] = rel
            if f.lower().endswith(".md"):
                md_files.append(rel)

    errors = []
    warnings = []
    file_headings = {}
    file_texts = {}
    cross_domain = Counter()
    game_status_counts = Counter()

    # Pass 1: Read files, parse headings, check frontmatter, headings, URLs, stale text
    for rel in md_files:
        full = os.path.join(ROOT, rel.replace("/", os.sep))
        with open(full, "r", encoding="utf-8") as fh:
            text = fh.read()
        file_texts[rel] = text

        domain = rel.split("/")[0] if "/" in rel else "(root)"
        fname = os.path.basename(rel)
        clean = strip_code_fences(text)

        # Check stale staging prefixes in plain text (allow the explicit deprecation sentence in root AGENTS.md)
        if rel != "AGENTS.md":
            for bad in ("Gemini output/", "Codex output/"):
                if bad in clean:
                    errors.append(f"[STALE_PREFIX] {rel}: contains '{bad}'")

        # Headings & bilingual check
        headings = set()
        for idx, line in enumerate(clean.splitlines(), 1):
            m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
            if m:
                h = m.group(2).strip()
                headings.add(h)
                if "/" not in h:
                    errors.append(f"[HEADING_NOT_BILINGUAL] {rel}: heading '{h}' lacks '/'")
        file_headings[rel] = headings

        # Raw URLs check (only allowed inside GameDesign/)
        if domain != "GameDesign":
            no_inline = re.sub(r"`[^`]+`", "", clean)
            urls = URL_RE.findall(no_inline)
            for u in urls:
                errors.append(f"[RAW_URL] {rel}: disallowed URL {u}")

        # Frontmatter checks
        if "/" in rel and fname != "AGENTS.md":
            fm = parse_frontmatter(text)
            if fm is None:
                errors.append(f"[MISSING_FRONTMATTER] {rel}")
            elif rel.startswith(GAMES_DIR_REL + "/"):
                missing = REQUIRED_GAME_KEYS - set(fm.keys())
                if missing:
                    errors.append(f"[GAME_SCHEMA] {rel}: missing keys {sorted(missing)}")
                st = fm.get("analysis_status", "")
                if st not in VALID_ANALYSIS_STATUS:
                    errors.append(f"[GAME_SCHEMA] {rel}: invalid analysis_status='{st}'")
                else:
                    game_status_counts[st] += 1
                ft = fm.get("focus_tier", "")
                if ft not in VALID_FOCUS_TIER:
                    errors.append(f"[GAME_SCHEMA] {rel}: invalid focus_tier='{ft}'")
                ct = fm.get("dev_cost_tier", "")
                if ct not in VALID_COST_TIER:
                    errors.append(f"[GAME_SCHEMA] {rel}: invalid dev_cost_tier='{ct}'")
                # Filename hygiene in Games/
                if fname.startswith("."):
                    errors.append(f"[BAD_FILENAME] {rel}: starts with '.'")
                if fname.endswith("..md"):
                    errors.append(f"[BAD_FILENAME] {rel}: ends with '..md'")
                stem = fname[:-3]
                if " - " in stem:
                    l_part, r_part = stem.split(" - ", 1)
                    if l_part.strip().lower() == r_part.strip().lower():
                        warnings.append(f"[DUP_FILENAME] {rel}: redundant 'X - X' name")
            else:
                missing = REQUIRED_NOTE_KEYS - set(fm.keys())
                if missing:
                    errors.append(f"[NOTE_SCHEMA] {rel}: missing keys {sorted(missing)}")
                if fm.get("type", "") not in VALID_NOTE_TYPES:
                    errors.append(f"[NOTE_SCHEMA] {rel}: invalid type='{fm.get('type')}'")
                if fm.get("status", "") not in VALID_NOTE_STATUS:
                    errors.append(f"[NOTE_SCHEMA] {rel}: invalid status='{fm.get('status')}'")

    # Pass 2: Validate all wikilinks, anchors, and local markdown links
    for rel in md_files:
        src_dom = rel.split("/")[0] if "/" in rel else "(root)"
        clean = strip_code_fences(file_texts[rel])
        no_inline = re.sub(r"`[^`]+`", "", clean)

        for is_embed, raw in WIKILINK_RE.findall(no_inline):
            target_part = re.split(r"\\?\|", raw, maxsplit=1)[0].strip()
            if not target_part:
                continue
            if "#" in target_part:
                page_part, anchor = target_part.split("#", 1)
                page_part = page_part.strip()
                anchor = anchor.strip()
            else:
                page_part, anchor = target_part, None

            if page_part == "":
                resolved = rel
            else:
                c1 = page_part.lower()
                c2 = (page_part + ".md").lower()
                resolved = all_files_lower.get(c1) or all_files_lower.get(c2)

            if resolved is None:
                errors.append(f"[BROKEN_WIKILINK] {rel} --> [[{target_part}]]")
                continue

            if resolved != rel:
                tgt_dom = resolved.split("/")[0] if "/" in resolved else "(root)"
                if src_dom != tgt_dom and src_dom != "(root)" and tgt_dom != "(root)":
                    cross_domain[(src_dom, tgt_dom)] += 1

            if anchor and not anchor.startswith("^") and resolved in file_headings:
                if anchor not in file_headings[resolved]:
                    norm_set = {re.sub(r"[`*_]", "", h).strip() for h in file_headings[resolved]}
                    norm_a = re.sub(r"[`*_]", "", anchor).strip()
                    if norm_a not in norm_set:
                        errors.append(f"[BROKEN_ANCHOR] {rel} --> [[{target_part}]] (target: {resolved})")

        for is_embed, label, href in MD_LINK_RE.findall(no_inline):
            href = href.strip()
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            if href.startswith("#"):
                errors.append(f"[GITHUB_SLUG_LINK] {rel}: [{label}]({href}) -> use Obsidian [[#Heading|Label]]")
                continue
            href_clean = href.strip("<>")
            cur_dir = os.path.dirname(rel)
            c1 = os.path.normpath(os.path.join(ROOT, cur_dir, href_clean))
            c2 = os.path.normpath(os.path.join(ROOT, href_clean))
            if not os.path.exists(c1) and not os.path.exists(c2):
                errors.append(f"[BROKEN_LOCAL_LINK] {rel} --> ({href})")

    # Summary output
    print(f"Vault Lint Summary: {len(md_files)} markdown files checked")
    print(f"Game Archive cards: {sum(game_status_counts.values())} ({dict(game_status_counts)})")
    print(f"Cross-domain links: {sum(cross_domain.values())} across {len(cross_domain)} domain pairs")
    for (s, t), c in sorted(cross_domain.items(), key=lambda x: -x[1]):
        print(f"  {s} -> {t}: {c}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for e in errors[:50]:
        print("  ERROR:", e)
    for w in warnings[:20]:
        print("  WARN:", w)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
