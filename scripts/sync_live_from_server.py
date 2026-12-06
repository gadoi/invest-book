# -*- coding: utf-8 -*-
"""
Script: sync_live_from_server.py (invest-book — Antigravity + Obsidian Live Sync)
Kéo trực tiếp dữ liệu thật (15 mã, Tiền mặt NAV, Buffett Gate, Kinh tế lượng OLS/EWMA/VaR/Regime)
từ server http://10.7.0.19:8686 về Obsidian Vault cục bộ mà KHÔNG ghi đè phiếu luận điểm tay trong portfolio/theses/.
"""

import json
import urllib.request
from datetime import datetime
from pathlib import Path

BASE_URL = "http://10.7.0.19:8686"
VAULT_ROOT = Path(__file__).resolve().parent.parent


def get_json(path: str, timeout: int = 25):
    with urllib.request.urlopen(f"{BASE_URL}{path}", timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    print(f"[SYNC] Connecting to {BASE_URL} ...")
    rep = get_json("/api/v17/my_portfolio")
    econ = get_json("/api/v18/econometric_risk")

    k = rep.get("kpis") or {}
    rg = econ.get("market_regime") or {}
    pr = econ.get("portfolio_risk") or {}
    rows = rep.get("holdings") or []
    ps_map = {x["ticker"]: x for x in (econ.get("per_stock") or [])}
    today = datetime.now().strftime("%Y-%m-%d")

    pf_dir = VAULT_ROOT / "portfolio"
    h_dir = pf_dir / "holdings"
    t_dir = pf_dir / "theses"
    j_dir = VAULT_ROOT / "journal"
    for d in (h_dir, t_dir, j_dir):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Dashboard Danh mục
    dash_lines = [
        "---",
        'title: "Dashboard Danh Mục 15 Mã Real-Time"',
        'aliases: ["Portfolio Dashboard", "Danh mục 15 mã"]',
        f'updated_at: "{rep.get("updated_at", "")}"',
        f'regime: "{rg.get("code", "SIDEWAY")}"',
        f"portfolio_beta: {pr.get('portfolio_beta', 1.0)}",
        f"var_95_1d_vnd: {pr.get('var_95_1d_vnd', 0)}",
        "tags: [portfolio, dashboard, live-sync, econometrics]",
        "---",
        "",
        f"# 💼 Dashboard Danh Mục Đầu Tư Cá Nhân (Đồng bộ: `{rep.get('updated_at', '')}`)",
        "",
        f"> Nguồn Live: `http://10.7.0.19:8686` | Nhật ký hôm nay: [Nhật ký {today}](../journal/{today}.md) | Trang chủ: [Home](../Home.md)",
        "",
        "## 1. Bối Cảnh Thị Trường & Kinh Tế Lượng Thực Tế",
        f"- **Chế độ Thị trường (Regime):** {rg.get('label', 'SIDEWAY')} (`VN-Index`: **{rg.get('vnindex_last', 0)}** | MA20: `{rg.get('vnindex_ma20', 0)}` | MA50: `{rg.get('vnindex_ma50', 0)}`)",
        f"- **Khuyến nghị CP / Tiền mặt:** `{rg.get('recommended_equity_pct', 72)}% CP / {rg.get('recommended_cash_pct', 28)}% Tiền` | **Thực tế của tôi:** `{k.get('equity_ratio_pct', 100)}% CP / {k.get('cash_ratio_pct', 0)}% Tiền`",
        f"- **Tài sản:** Giá trị CP `{k.get('total_market_vnd', 0):,}đ` (Vốn `{k.get('total_cost_vnd', 0):,}đ`) | Tiền mặt `{k.get('cash_reserve_vnd', 0):,}đ` | **Tổng NAV:** `{k.get('total_nav_vnd', 0):,}đ`",
        f"- **Lãi/Lỗ CP:** `{k.get('total_pnl_vnd', 0):+,}đ` (`{k.get('total_pnl_pct', 0):+.2f}%`) | Win Rate: `{k.get('win_count', 0)}/{k.get('total_tickers', 0)}` (`{k.get('win_rate_pct', 0)}%`)",
        f"- **Kinh tế lượng:** Beta `β = {pr.get('portfolio_beta', 1.0)}` | EWMA Vol `{pr.get('annualized_vol_pct', 0)}%/năm` | **VaR 95% (1 phiên):** `-{pr.get('var_95_1d_vnd', 0):,}đ` | **CVaR đuôi:** `-{pr.get('cvar_95_1d_vnd', 0):,}đ`",
        f"- **Đa dạng hóa thực:** `{pr.get('effective_n_stocks', 0)}/{pr.get('actual_n_stocks', 0)}` mã | Cụm Bank: `{pr.get('bank_cluster_weight_pct', 0)}% NAV` (`{pr.get('bank_cluster_risk_pct', 0)}% Rủi ro`) | Cụm Dầu khí: `{pr.get('oil_cluster_weight_pct', 0)}% NAV` (`{pr.get('oil_cluster_risk_pct', 0)}% Rủi ro`)",
        f"- **Ngân sách rủi ro/lệnh (`1.5% NAV`):** `{pr.get('risk_budget_per_trade_vnd', 0):,}đ` | **Zero-Margin Survival (-50%):** còn `{int(round(k.get('total_market_vnd', 0)*0.5 + k.get('cash_reserve_vnd', 0), -3)):,}đ`",
        "",
        "## 2. Bảng Điều Hành 15 Mã Thực Tế",
        "| Mã | SL Tổng | Giá vốn | Thị giá Live | Lãi/Lỗ | TT % | Đề xuất TT | Beta | Buffett Gate | Hành động hôm nay | Phiếu Thesis |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |",
    ]
    for r in rows:
        tk = r["ticker"]
        es = ps_map.get(tk, {})
        dash_lines.append(
            f"| [{tk}](holdings/{tk}.md) | {r['shares_total']:,} | {r['avg_cost']:,} | {r['market_price']:,} | "
            f"{r['pnl_pct']:+.1f}% | {r['weight_pct']}% | {es.get('suggested_weight_pct', 0)}% | {es.get('beta', 1.0)} | "
            f"{r.get('buffett_gate_badge', '')} | {r.get('action_badge', '')} | [Thesis](theses/{tk}_Thesis.md) |"
        )
    dash_lines.append("")
    (pf_dir / "00-portfolio-dashboard.md").write_text("\n".join(dash_lines), encoding="utf-8")

    # 2. Holdings (Auto-overwrite) & Theses (Non-destructive)
    theses_created = 0
    for r in rows:
        tk = r["ticker"]
        es = ps_map.get(tk, {})
        h_md = "\n".join([
            "---",
            f'title: "Hồ Sơ Định Lượng: {tk}"',
            f'ticker: "{tk}"',
            f"market_price: {r['market_price']}",
            f"pnl_pct: {r['pnl_pct']}",
            f"beta: {es.get('beta', 1.0)}",
            f'buffett_gate: "{r.get("buffett_gate_code", "")}"',
            f"tags: [holding, {tk.lower()}]",
            "---",
            "",
            f"# 📊 Hồ Sơ Định Lượng Live: {tk} ({r.get('name', tk)})",
            "",
            f"> Quay lại: [Dashboard Danh mục](../00-portfolio-dashboard.md) | Phiếu Luận điểm tay: [Phiếu Thesis {tk}](../theses/{tk}_Thesis.md)",
            "",
            "## 1. Cổng Kiểm Định Buffett",
            f"- **Kết luận:** {r.get('buffett_gate_badge', '')}",
            f"- **Lý luận:** {r.get('buffett_gate_note', '')}",
            "",
            "## 2. Vị Thế, Định Giá & Kinh Tế Lượng",
            f"- **SL Tổng:** `{r['shares_total']:,}` CP (Được GD: `{r['shares_tradable']:,}` | Chờ về T+2.5: `{r['shares_pending']:,}`)",
            f"- **Giá vốn:** `{r['avg_cost']:,}đ` | **Thị giá Live:** `{r['market_price']:,}đ` (`{r['day_change_pct']:+.2f}%`) | **Lãi/Lỗ:** `{r['pnl_vnd']:+,}đ` (`{r['pnl_pct']:+.2f}%`)",
            f"- **Tỷ trọng:** `{r['weight_pct']}%` (Đề xuất Risk-Parity: `{es.get('suggested_weight_pct', 0)}%`) | **Hạn mức mua thêm tối đa:** `{es.get('max_add_vnd', 0):,}đ` (~`{es.get('max_add_shares', 0):,}` CP)",
            f"- **BCTC:** `{r['bctc_score']}đ` | **Tích sản 10N:** `{r['compounder_10y_score']}đ` | **RNAV:** `{r['rnav']:,}đ` (`+{r['upside_rnav_pct']}%`)",
            f"- **Beta:** `{es.get('beta', 1.0)}` | **Alpha/năm:** `{es.get('alpha_annual_pct', 0):+.1f}%` | **EWMA Vol:** `{es.get('ewma_vol_annual_pct', 0)}%/năm` | **Đóng góp rủi ro:** `{es.get('risk_contribution_pct', 0)}%`",
            f"- **Stress-Test VN-Index -5%:** `{es.get('stress_minus_5pct_vnd', 0):,}đ`",
            "",
            "## 3. Hành Động Kỷ Luật Hôm Nay",
            f"- **Lệnh:** {r.get('action_badge', '')}",
            f"- **✂️ Cắt lỗ / Cơ cấu:** {r.get('stop_loss_rule', '')}",
            f"- **🎯 Chốt lời:** {r.get('take_profit_rule', '')}",
            f"- **➕ Vùng Gia tăng:** {r.get('add_on_rule', '')}",
            "",
        ])
        (h_dir / f"{tk}.md").write_text(h_md, encoding="utf-8")

        t_path = t_dir / f"{tk}_Thesis.md"
        if not t_path.exists():
            t_md = "\n".join([
                "---",
                f'title: "Phiếu Luận Điểm Buffett & Kill Switch: {tk}"',
                f'ticker: "{tk}"',
                f'created: "{today}"',
                f"tags: [thesis, buffett, moat, {tk.lower()}]",
                "---",
                "",
                f"# 🏰 Phiếu Luận Điểm Buffett & Kill Switch: {tk}",
                "",
                f"> Hồ sơ Live: [Hồ sơ {tk}](../holdings/{tk}.md) | Checklist: [Checklist Trước Mua](../../08-checklists-and-playbooks/pre-buy-investment-checklist.md) | [8 Ngụy biện](../../06-critical-thinking-and-anti-fallacies/8-investment-fallacies-checklist.md)",
                "",
                "## 1. Con Hào Kinh Tế (Economic Moat)",
                f"- *Ghi chú vị thế hiện tại:* {r.get('note', '')}",
                "- *(Tự điền phân tích lợi thế cạnh tranh 5–10 năm của doanh nghiệp tại đây...)*",
                "",
                "## 2. Ban Lãnh Đạo & Skin In The Game",
                "- [ ] Cổ tức tiền mặt thật đều đặn / Không in giấy pha loãng bất thường?",
                "",
                "## 3. Điều Kiện Phá Vỡ Luận Điểm — KILL SWITCH (Khi Nào DN Bị Hỏng?)",
                "1. OCF âm liên tiếp 2 quý trong khi vẫn báo lãi giấy.",
                "2. Phát hành pha loãng > 20%/năm làm suy giảm EPS.",
                "3. Mất lợi thế cạnh tranh lõi hoặc nợ vay vượt ngưỡng an toàn.",
                "",
                "## 4. Cam Kết Khi Màn Hình Đỏ Rực (Pre-commitment)",
                "- Nếu giá giảm `-15%` theo thị trường chung nhưng **3 điều kiện Kill Switch KHÔNG xảy ra**: cam kết **KHÔNG bán tháo hoảng loạn**, chỉ xử lý theo [Quy trình Màn hình Đỏ rực](../../08-checklists-and-playbooks/red-screen-panic-protocol.md).",
                "",
            ])
            t_path.write_text(t_md, encoding="utf-8")
            theses_created += 1

    # 3. Daily journal (create if missing)
    j_path = j_dir / f"{today}.md"
    if not j_path.exists():
        j_md = "\n".join([
            "---",
            f'title: "Nhật Ký Thị Trường & Tâm Lý — {today}"',
            f'date: "{today}"',
            f"vnindex: {rg.get('vnindex_last', 0)}",
            f'regime: "{rg.get("code", "SIDEWAY")}"',
            "tags: [journal, daily-log]",
            "---",
            "",
            f"# 🗓️ Nhật Ký Thị Trường & Trạng Thái Thần Kinh — {today}",
            "",
            f"- **VN-Index:** `{rg.get('vnindex_last', 0)}` | **Chế độ:** {rg.get('label', '')}",
            f"- **Tổng NAV:** `{k.get('total_nav_vnd', 0):,}đ` (CP `{k.get('total_market_vnd', 0):,}đ` + Tiền `{k.get('cash_reserve_vnd', 0):,}đ`)",
            f"- **Lãi/Lỗ CP:** `{k.get('total_pnl_vnd', 0):+,}đ` (`{k.get('total_pnl_pct', 0):+.2f}%`) | **VaR 95%:** `-{pr.get('var_95_1d_vnd', 0):,}đ`",
            "",
            "## 🧠 Kiểm Tra Trạng Thái Thần Kinh (Steenbarger)",
            "- [ ] Tâm lý hôm nay: `Bình tĩnh` / `FOMO` / `Lo âu muốn bán tháo`?",
            "- [ ] Ghi chú quan sát thị trường & quyết định hôm nay: ...",
            "",
        ])
        j_path.write_text(j_md, encoding="utf-8")

    print(f"[SYNC OK] holdings={len(rows)}, theses_created={theses_created}, dashboard & journal updated.")


if __name__ == "__main__":
    main()
