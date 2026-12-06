"""Open-source Amazon US Price Tracker, BSR History & Sales Estimator (Streamlit).

Powered by ParseShelf's free zero-auth public JSON endpoint:
  https://parseshelf.com/api/v1/public/asin-badge/{ASIN}.json
Not affiliated with Amazon.
"""
from __future__ import annotations

import re
import pandas as pd
import requests
import streamlit as st

BADGE_API = "https://parseshelf.com/api/v1/public/asin-badge/{asin}.json"
CHART_SVG = "https://parseshelf.com/best-sellers/badge/chart/{asin}.svg"
ASIN_RE = re.compile(r"(?:/dp/|/gp/product/|/asin/|^)([A-Z0-9]{10})(?:[/?#]|$)", re.I)

st.set_page_config(page_title="Amazon Price Tracker & BSR Sales Estimator", layout="wide")
st.title("Amazon US Price Tracker, BSR History & FBA Profit Estimator")
st.caption(
    "Free open-source dashboard powered by [ParseShelf](https://parseshelf.com/) "
    "daily US Best Sellers observations (not affiliated with Amazon)."
)

raw = st.text_input(
    "Enter an Amazon US ASIN or product URL",
    value="B0CQVWW5QK",
    placeholder="B0CQVWW5QK or https://www.amazon.com/dp/B0CQVWW5QK",
)
match = ASIN_RE.search(raw.strip())

if not match:
    st.info("Paste a valid 10-character Amazon ASIN (e.g. `B0CQVWW5QK`) or Amazon product URL.")
    st.stop()

asin = match.group(1).upper()

@st.cache_data(ttl=1800)
def fetch_asin(target_asin: str) -> tuple[int, dict]:
    resp = requests.get(BADGE_API.format(asin=target_asin), timeout=15)
    try:
        payload = resp.json()
    except Exception:
        payload = {}
    return resp.status_code, payload

status, data = fetch_asin(asin)
if status != 200:
    st.warning(
        f"ASIN `{asin}` is not currently in ParseShelf's 200 tracked US Best Sellers lists (HTTP {status}). "
        f"Run a free 5-row live preview at [ParseShelf Amazon Parser](https://parseshelf.com/free-amazon-parser/)."
    )
    st.stop()

col_img, col_meta = st.columns([1, 3])
with col_img:
    img = data.get("highres_image_url") or data.get("image_url")
    if img:
        st.image(img, width=220)
with col_meta:
    st.subheader(data.get("title") or asin)
    st.write(
        f"**ASIN:** `{asin}` · **Category:** {data.get('category') or data.get('department')} · "
        f"**Last observed:** {data.get('observed_date') or '—'} · "
        f"[Full history on ParseShelf]({data.get('parseshelf_url')})"
    )
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Current Price", f"${data['price_now']:,.2f}" if data.get("price_now") is not None else "—")
    k2.metric("Current BSR", f"#{data['latest_rank']:,}" if data.get("latest_rank") is not None else "—")
    k3.metric("Est. Monthly Units", f"{data['est_monthly_units']:,}" if data.get("est_monthly_units") else "—")
    k4.metric("2026 FBA Net Payout", f"${data['fba_net_payout']:,.2f}" if data.get("fba_net_payout") is not None else "—")
    k5.metric("14d AI Lookups", f"{int(data.get('total_ai_14d') or 0):,}")

c1, c2 = st.columns(2)
with c1:
    st.markdown("### 30-Day Observed Price History (USD)")
    p_pts = data.get("price_points") or []
    if p_pts:
        df_p = pd.DataFrame(p_pts, columns=["date", "price_usd"]).set_index("date")
        st.line_chart(df_p)
    else:
        st.info("No recent USD price observations.")
with c2:
    st.markdown("### 30-Day Observed Best Sellers Rank (Lower = Better)")
    r_pts = data.get("rank_points") or []
    if r_pts:
        df_r = pd.DataFrame(r_pts, columns=["date", "rank"]).set_index("date")
        st.line_chart(df_r)
    else:
        st.info("No recent rank observations.")

st.markdown("### Export & Embed")
if p_pts or r_pts:
    merged = pd.merge(
        pd.DataFrame(r_pts, columns=["date", "bsr_rank"]),
        pd.DataFrame(p_pts, columns=["date", "price_usd"]),
        on="date",
        how="outer",
    ).sort_values("date")
    st.download_button(
        "Download Observed History CSV",
        merged.to_csv(index=False).encode("utf-8"),
        file_name=f"{asin}-price-bsr-history.csv",
        mime="text/csv",
    )

st.code(
    f'[![{asin} Amazon BSR & Price History]({CHART_SVG.format(asin=asin)})](https://parseshelf.com/best-sellers/asin/{asin}/)',
    language="markdown",
)
