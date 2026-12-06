# -*- coding: utf-8 -*-
"""
Tạo 3 danh mục thư viện sách chuẩn trong invest-book/books/ bằng cách quét trực tiếp 5 thư mục thật trên ổ D
để mọi đường dẫn file:/// đều chính xác 100% và mở thẳng file PDF/EPUB khi bấm trong Obsidian.
"""

import urllib.parse
from pathlib import Path

VAULT_ROOT = Path(r"C:\Users\gd\.gemini\antigravity\scratch\invest-book")
BOOKS_DIR = VAULT_ROOT / "books"
BOOKS_DIR.mkdir(parents=True, exist_ok=True)

FOLDERS = [
    ("Nhóm A — Ray Dalio & Chu kỳ Nợ Vĩ mô", Path(r"D:\2026\HOCTAP\tam ly\Ray Dalio")),
    ("Nhóm B — Lịch sử Thị trường, Chu kỳ & Kinh điển", Path(r"D:\2026\HOCTAP\Thi truong\Sach hay ve tt-lich su")),
    ("Nhóm C — Chứng khoán, Hành vi & Tâm lý Giao dịch", Path(r"D:\2026\HOCTAP\Thi truong\Sach tt ck - tam ly")),
    ("Nhóm D — Tư duy Phản biện, Ngụy biện & Thần kinh học", Path(r"D:\2026\HOCTAP\tam ly\Tam ly hoc - than kinh học")),
]

FILTER_OUT_KEYWORDS = (
    "jekyll island", "empire of", "tragedy", "diện-tướng", "dien-tuong",
    "tape reading", "reminiscences of a stock operator", "power elite",
    "brainwashing", "fabric of the cosmos", "gödels", "strange loop", "zen and the art"
)


def to_file_uri(p: Path) -> str:
    posix = p.as_posix()
    encoded = urllib.parse.quote(posix, safe="/:")
    return f"file:///{encoded}"


def classify_book(fname: str):
    low = fname.lower()
    if any(k in low for k in FILTER_OUT_KEYWORDS):
        return "⚠️ Tham khảo ngoài lề / KHÔNG bê nguyên vào mô hình 2026", "[Những thứ KHÔNG bê nguyên](../06-critical-thinking-and-anti-fallacies/what-not-to-copy-in-2026.md)"
    if any(k in low for k in ("dalio", "debt", "world order", "volcker", "great leveler", "capital in the twenty")):
        return "🟢 Cốt lõi Vĩ mô & Chu kỳ Nợ", "[Chu kỳ Nợ Ray Dalio](../02-macro-and-debt-cycles/dalio-big-debt-cycles-and-liquidity.md)"
    if any(k in low for k in ("howard marks", "market cycle")):
        return "🟢 Cốt lõi Vị trí Chu kỳ", "[Con lắc Howard Marks](../02-macro-and-debt-cycles/howard-marks-cycle-and-pendulum.md)"
    if any(k in low for k in ("soros", "alchemy", "manias", "great crash", "extraordinary popular")):
        return "🟢 Cốt lõi Phản hồi & Bong bóng", "[Soros & Kindleberger](../02-macro-and-debt-cycles/soros-reflexivity-and-kindleberger.md)"
    if any(k in low for k in ("taleb", "fooled by randomness", "skin in the game")):
        return "🟢 Cốt lõi Đuôi béo & Skin in the Game", "[Taleb — Đuôi béo](../05-behavioral-finance-and-neuroscience/taleb-fat-tails-and-randomness.md)"
    if any(k in low for k in ("shefrin", "montier", "thaler", "misbehaving", "behavioural", "behavio", "tai-chinh-hanh-vi", "tam-lý")):
        return "🟢 Cốt lõi Tài chính Hành vi", "[Disposition Effect](../05-behavioral-finance-and-neuroscience/disposition-effect-and-loss-aversion.md)"
    if any(k in low for k in ("douglas", "steenbarger", "tradingcoach", "thoa-t-ba-y")):
        return "🟢 Cốt lõi Áp lực Thần kinh & Kỷ luật", "[Thần kinh học Áp lực](../05-behavioral-finance-and-neuroscience/neuroscience-pressure-protocol.md)"
    if any(k in low for k in ("arguments", "blindspot", "mcraney", "not so smart", "how minds change", "đỡ ngu ngơ")):
        return "🟢 Cốt lõi Tư duy Phản biện & Chống Ngụy biện", "[8 Ngụy biện](../06-critical-thinking-and-anti-fallacies/8-investment-fallacies-checklist.md)"
    if any(k in low for k in ("nhà-đầu-tư-thông-minh", "stock-analysis", "quản-trị-rủi-ro")):
        return "🟢 Cốt lõi Định giá & Quản trị Rủi ro", "[Định giá 4 tầng](../03-bctc-forensic-and-valuation/modern-valuation-4tier-bvps-rnav.md)"
    return "🔵 Tham khảo Kỹ thuật / Thị trường VN", "[Vi cấu trúc TTCK VN](../07-vn-market-microstructure/vn-board-rules-t25-etf-foreign.md)"


def collect_books(folder: Path):
    if not folder.exists():
        return []
    exts = {".pdf", ".epub"}
    files = sorted([f for f in folder.iterdir() if f.is_file() and f.suffix.lower() in exts], key=lambda x: x.name.lower())
    return files


def build_master():
    lines = [
        "---",
        'title: "Thư Viện Tổng Hợp Sách Gốc (Link Mở Thẳng PDF/EPUB Ổ D)"',
        'aliases: ["Thư viện sách đầu tư", "Master Book Library"]',
        "tags: [books, library, sources]",
        'updated: "2026-12-06"',
        "---",
        "",
        "# 📚 Thư Viện Tổng Hợp Sách Gốc (Click Mở Thẳng File Trên Ổ D)",
        "",
        "> Toàn bộ đường dẫn `file:///` bên dưới được kiểm chứng tồn tại trực tiếp trên ổ `D:\\2026\\HOCTAP\\` — bấm trực tiếp trong **Obsidian** để mở sách PDF/EPUB gốc. Xem danh mục chuyên sâu: [Sách Vĩ mô & Ray Dalio](macro-and-dalio-catalog.md) · [Sách Tâm lý, Thần kinh & Ngụy biện](psychology-and-neuroscience-catalog.md).",
        "",
    ]
    total = 0
    for grp_title, folder in FOLDERS:
        files = collect_books(folder)
        lines.append(f"## {grp_title} (`{len(files)}` file)")
        lines.append(f"*Thư mục gốc:* `{folder}`\n")
        lines.append("| # | File Sách Gốc (Click mở thẳng) | Phân loại Thực chiến 2026 | Chương ứng dụng |")
        lines.append("| :-: | :--- | :--- | :--- |")
        for idx, f in enumerate(files, 1):
            total += 1
            uri = to_file_uri(f)
            cat, link = classify_book(f.name)
            safe_label = f.name.replace("|", "-")
            lines.append(f"| {idx} | [{safe_label}]({uri}) | {cat} | {link} |")
        lines.append("")
    lines.append(f"---\n*Tổng số tài liệu gốc đã lập chỉ mục & xác thực tồn tại trên đĩa: **{total} file**.*\n")
    (BOOKS_DIR / "investment-master-library.md").write_text("\n".join(lines), encoding="utf-8")
    return total


def build_sub_catalog(filename: str, title: str, folder_indices, intro: str):
    lines = [
        "---",
        f'title: "{title}"',
        "tags: [books, catalog, sources]",
        'updated: "2026-12-06"',
        "---",
        "",
        f"# 📖 {title}",
        "",
        f"> {intro} | Quay lại [Thư viện Tổng hợp](investment-master-library.md).",
        "",
    ]
    for i in folder_indices:
        grp_title, folder = FOLDERS[i]
        files = collect_books(folder)
        lines.append(f"## {grp_title} (`{len(files)}` file)")
        lines.append("| # | File Sách Gốc | Phân loại 2026 | Chương liên kết |")
        lines.append("| :-: | :--- | :--- | :--- |")
        for idx, f in enumerate(files, 1):
            uri = to_file_uri(f)
            cat, link = classify_book(f.name)
            safe_label = f.name.replace("|", "-")
            lines.append(f"| {idx} | [{safe_label}]({uri}) | {cat} | {link} |")
        lines.append("")
    (BOOKS_DIR / filename).write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    tot = build_master()
    build_sub_catalog(
        "macro-and-dalio-catalog.md",
        "Danh Mục Sách Vĩ Mô, Ray Dalio & Lịch Sử Khủng Hoảng",
        [0, 1],
        "Tổng hợp chi tiết toàn bộ sách Ray Dalio, Chu kỳ Nợ, Howard Marks, Soros, Kindleberger và Lịch sử Khủng hoảng.",
    )
    build_sub_catalog(
        "psychology-and-neuroscience-catalog.md",
        "Danh Mục Sách Tài Chính Hành Vi, Áp Lực Thần Kinh & Ngụy Biện",
        [2, 3],
        "Tổng hợp chi tiết toàn bộ sách Shefrin, Montier, Mark Douglas, Steenbarger, David McRaney, Banaji và Anthony Weston.",
    )
    print(f"[BOOKS OK] Indexed {tot} verified local book files with exact file:/// links.")
