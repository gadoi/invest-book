# -*- coding: utf-8 -*-
"""
Script: build_mkdocs_local.py
Build cục bộ MkDocs Material + AES-256 y hệt quy trình GitHub Actions (stage sạch vào _mkdocs_src -> build ra _site).
"""

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_mkdocs_src"
SITE = ROOT / "_site"
EXCLUDE_TOP = {
    ".git", ".github", ".obsidian", ".agents", "_mkdocs_src", "_site",
    "portfolio", "journal", "raw", "scripts", "mkdocs.yml",
    "requirements-docs.txt", ".gitignore", "DEPLOY_AUTH_GUIDE.md",
}

if SRC.exists():
    shutil.rmtree(SRC)
SRC.mkdir(parents=True, exist_ok=True)

for item in ROOT.iterdir():
    if item.name in EXCLUDE_TOP:
        continue
    dst = SRC / item.name
    if item.is_dir():
        shutil.copytree(item, dst)
    else:
        shutil.copy2(item, dst)

cfg_text = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
cfg_local = cfg_text.replace("docs_dir: .", "docs_dir: _mkdocs_src").replace("site_dir: ../_invest_site", "site_dir: _site")
tmp_cfg = ROOT / "_mkdocs_local.yml"
tmp_cfg.write_text(cfg_local, encoding="utf-8")

try:
    res = subprocess.run(
        [
            "uv", "run",
            "--with", "mkdocs-material>=9.5.0",
            "--with", "mkdocs-encryptcontent-plugin>=3.1.0",
            "--with", "pymdown-extensions>=10.7.0",
            "mkdocs", "build", "-f", str(tmp_cfg),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    if res.returncode != 0:
        raise SystemExit(res.returncode)
    idx_html = (SITE / "index.html").read_text(encoding="utf-8")
    has_pw = "mkdocs-content-password" in idx_html
    has_vn = "Tài liệu nghiên cứu đầu tư riêng tư" in idx_html
    html_count = len(list(SITE.rglob("*.html")))
    print(f"[MKDOCS OK] html_pages={html_count} | AES256_LOGIN_FORM={has_pw} | VN_PROMPT={has_vn}")
finally:
    if tmp_cfg.exists():
        tmp_cfg.unlink()
    if SRC.exists():
        shutil.rmtree(SRC)
