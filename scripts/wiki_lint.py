# -*- coding: utf-8 -*-
"""
Script: wiki_lint.py (Kiểm toán toàn bộ Obsidian Vault invest-book)
Kiểm tra:
  1. 0 broken internal markdown links ([text](relative.md))
  2. 0 broken local book links ([text](file:///D:/...))
  3. 0 lỗi xuống dòng '\n' trong khối ```mermaid ... ```
  4. Mọi bài chuyên khảo trong 01-*..08-* và books/ đều có mặt trong SUMMARY.md
"""

import re
import urllib.parse
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent


def run_lint():
    md_files = sorted(VAULT_ROOT.rglob("*.md"))
    broken_internal = []
    broken_file_uris = []
    mermaid_newline_errs = []

    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    mermaid_re = re.compile(r"```mermaid(.*?)```", flags=re.S)

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # Strip fenced code blocks and inline code spans before scanning markdown links
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.S)
        text_no_code = re.sub(r"`[^`]+`", "", text_no_code)
        # Check links
        for target in link_re.findall(text_no_code):
            t = target.strip()
            if t.startswith(("http://", "https://", "#")):
                continue
            if t.startswith("file:///"):
                raw_path = urllib.parse.unquote(t[len("file:///"):])
                if not Path(raw_path).exists():
                    broken_file_uris.append((md.relative_to(VAULT_ROOT).as_posix(), raw_path))
            else:
                rel_clean = t.split("#", 1)[0]
                if not rel_clean:
                    continue
                resolved = (md.parent / rel_clean).resolve()
                if not resolved.exists():
                    broken_internal.append((md.relative_to(VAULT_ROOT).as_posix(), t))

        # Check Mermaid blocks for literal \n
        for block in mermaid_re.findall(text):
            if "\\n" in block:
                mermaid_newline_errs.append(md.relative_to(VAULT_ROOT).as_posix())

    # Check SUMMARY.md coverage for chapters & books
    summary_txt = (VAULT_ROOT / "SUMMARY.md").read_text(encoding="utf-8")
    unindexed = []
    for md in md_files:
        rel = md.relative_to(VAULT_ROOT).as_posix()
        if rel.startswith(("01-", "02-", "03-", "04-", "05-", "06-", "07-", "08-", "books/")):
            if rel not in summary_txt:
                unindexed.append(rel)

    print(f"[WIKI-LINT] Scanned {len(md_files)} markdown files.")
    print(f"  Broken internal links : {len(broken_internal)}")
    print(f"  Broken file:/// links : {len(broken_file_uris)}")
    print(f"  Mermaid \\n errors     : {len(mermaid_newline_errs)}")
    print(f"  Unindexed chapters    : {len(unindexed)}")
    for x in broken_internal[:10]:
        print("   [BROKEN INT]", x)
    for x in broken_file_uris[:10]:
        print("   [BROKEN URI]", x)
    for x in mermaid_newline_errs[:10]:
        print("   [MERMAID ERR]", x)
    for x in unindexed[:10]:
        print("   [UNINDEXED]", x)

    if broken_internal or broken_file_uris or mermaid_newline_errs or unindexed:
        raise SystemExit(1)
    print("[WIKI-LINT] ALL CHECKS PASSED (0 ERRORS)!")


if __name__ == "__main__":
    run_lint()
