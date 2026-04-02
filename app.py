"""
╔══════════════════════════════════════════════════════════════╗
║   🔬 END-TO-END DATA PIPELINE — Beginner's Walkthrough       ║
║   Chapter 6.7 — Data Pipeline Demonstration                  ║
║                                                              ║
║   Student : Lukesh Oli   |   Roll No : 20                    ║
║                                                              ║
║   Run with:  streamlit run app.py                            ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from pipeline.ingest    import ingest_data
from pipeline.clean     import clean_data
from pipeline.transform import transform_data
from pipeline.analyze   import analyze_data

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Data Pipeline Walkthrough",
    page_icon="🔬",
    layout="wide",
)

# ─────────────────────────────────────────────────────────────
# CUSTOM STYLING
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0f0e1a; color: #e2e8f0; }
    .stApp h1, .stApp h2, .stApp h3 { color: #c7d2fe; }
    .explainer {
        background: #1a1a2e;
        border-radius: 8px;
        padding: 12px 16px;
        color: #9ca3af;
        font-size: 14px;
        margin-bottom: 16px;
        border: 1px solid #2d2d4e;
    }
    section[data-testid="stSidebar"] { background: #0c0b18 !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
STEPS = [
    "📥 Step 1 — Ingestion",
    "🧹 Step 2 — Cleaning",
    "⚙️  Step 3 — Transformation",
    "📊 Step 4 — Analysis",
    "📈 Step 5 — Visualization",
]

with st.sidebar:
    st.markdown("### 🗂️ Pipeline Steps")
    st.caption("Choose how far through the pipeline to go:")
    step = st.radio("Show steps up to:", STEPS, index=0)
    current_step = STEPS.index(step) + 1
    st.divider()
    st.caption("📌 **Each step builds on the previous one.**\nWork through them in order.")
    st.progress(current_step / len(STEPS), text=f"Step {current_step} / {len(STEPS)}")
    st.divider()
    st.markdown("**Student Info**")
    st.caption("👤 Lukesh Oli")
    st.caption("🎫 Roll No: 20")
    st.caption("📖 Chapter 6.7 — Data Pipeline")

# ─────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────
st.markdown("## 🔬 Data Pipeline — Beginner's Walkthrough")
st.markdown("**Chapter 6.7 &nbsp;|&nbsp; Lukesh Oli &nbsp;|&nbsp; Roll No: 20**")
st.markdown("Use the sidebar to reveal each stage of the pipeline one step at a time.")
st.divider()

# ─────────────────────────────────────────────────────────────
# RUN PIPELINE
# ─────────────────────────────────────────────────────────────
raw_df                           = ingest_data()
clean_df, clean_log, clean_stats = clean_data(raw_df)
monthly, by_product, by_region   = transform_data(clean_df)
kpis                             = analyze_data(monthly, by_product, by_region)

# ─────────────────────────────────────────────────────────────
# CHART THEME
# ─────────────────────────────────────────────────────────────
CHART_BG   = "#0c0b18"
GRID_COLOR = "#1f2937"
FONT_COLOR = "#9ca3af"
COLORS     = ["#6366f1", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4"]

def chart_layout(fig, title=""):
    fig.update_layout(
        title=title,
        paper_bgcolor=CHART_BG, plot_bgcolor=CHART_BG,
        font_color=FONT_COLOR, font_family="Courier New",
        title_font_color="#c7d2fe",
        xaxis=dict(gridcolor=GRID_COLOR, linecolor=GRID_COLOR),
        yaxis=dict(gridcolor=GRID_COLOR, linecolor=GRID_COLOR),
        legend=dict(bgcolor=CHART_BG, bordercolor="#2d2d4e"),
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig

# ════════════════════════════════════════════════════════════
# STEP 1 — INGESTION
# ════════════════════════════════════════════════════════════
if current_step >= 1:
    with st.expander("📥 Step 1 — Data Ingestion", expanded=True):
        st.markdown("""<div class="explainer">
        💡 <strong>What's happening?</strong> We load raw sales records — just like opening a CSV file or
        reading from a database. We don't change anything yet, we just bring the data in and take a look.
        </div>""", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        col1.metric("📋 Records loaded", len(raw_df))
        col2.metric("📅 First date", str(raw_df["date"].iloc[0]))
        col3.metric("📅 Last date",  str(raw_df["date"].iloc[-1]))

        def highlight_bad(row):
            if row["quantity"] != row["quantity"] or str(row["quantity"]) == "None":
                return ["background-color: #2d1800"] * len(row)
            try:
                if float(row["quantity"]) < 0:
                    return ["background-color: #200e0e"] * len(row)
            except (ValueError, TypeError):
                pass
            return [""] * len(row)

        st.dataframe(raw_df.style.apply(highlight_bad, axis=1),
                     use_container_width=True, height=420)
        st.caption("🔴 Red rows = data problems we'll fix in the next step")

# ════════════════════════════════════════════════════════════
# STEP 2 — CLEANING
# ════════════════════════════════════════════════════════════
if current_step >= 2:
    with st.expander("🧹 Step 2 — Data Cleaning", expanded=True):
        st.markdown("""<div class="explainer">
        💡 <strong>What's happening?</strong> We scan every row for problems. Missing values get a
        sensible default. Rows with impossible values (like negative quantities) are removed entirely.
        </div>""", unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("📥 Raw",     clean_stats["raw"])
        c2.metric("⚠️ Fixed",  clean_stats["fixed"],   delta="filled with 1",  delta_color="off")
        c3.metric("❌ Removed", clean_stats["skipped"], delta="bad data",       delta_color="inverse")
        c4.metric("✅ Clean",   clean_stats["clean"])

        st.markdown("#### 🪵 Cleaning Log")
        for _, row in clean_log.iterrows():
            color = "#f59e0b" if "Fixed" in row["type"] else "#ef4444"
            bg    = "#1c1a00"  if "Fixed" in row["type"] else "#200e0e"
            st.markdown(
                f'<div style="padding:8px 12px;margin-bottom:6px;border-radius:6px;'
                f'background:{bg};border-left:3px solid {color};font-size:13px;">'
                f'{row["type"]}: {row["message"]}</div>',
                unsafe_allow_html=True,
            )
        st.markdown("#### ✅ Clean Data")
        st.dataframe(clean_df, use_container_width=True, height=320)

# ════════════════════════════════════════════════════════════
# STEP 3 — TRANSFORMATION
# ════════════════════════════════════════════════════════════
if current_step >= 3:
    with st.expander("⚙️ Step 3 — Data Transformation", expanded=True):
        st.markdown("""<div class="explainer">
        💡 <strong>What's happening?</strong> We reshape individual rows into aggregated summaries —
        like pivot tables. Totals by month, product, and region.
        </div>""", unsafe_allow_html=True)

        t1, t2, t3 = st.columns(3)
        with t1:
            st.markdown("**📅 Monthly Totals**")
            st.dataframe(monthly.style.format({"revenue": "${:,.2f}"}),
                         use_container_width=True, hide_index=True)
        with t2:
            st.markdown("**🏷️ By Product**")
            st.dataframe(by_product.style.format({"revenue": "${:,.2f}"}),
                         use_container_width=True, hide_index=True)
        with t3:
            st.markdown("**🌍 By Region**")
            st.dataframe(by_region.style.format({"revenue": "${:,.2f}"}),
                         use_container_width=True, hide_index=True)

# ════════════════════════════════════════════════════════════
# STEP 4 — ANALYSIS / KPIs
# ════════════════════════════════════════════════════════════
if current_step >= 4:
    with st.expander("📊 Step 4 — Analysis & KPIs", expanded=True):
        st.markdown("""<div class="explainer">
        💡 <strong>What's happening?</strong> KPIs (Key Performance Indicators) are headline numbers
        that summarise business performance at a glance.
        </div>""", unsafe_allow_html=True)

        kpi_icons = {
            "Total Revenue":      "💰",
            "Total Units Sold":   "📦",
            "Total Transactions": "🧾",
            "Avg Order Value":    "📈",
            "Best Month":         "📅",
            "Best Product":       "🏆",
            "Best Region":        "🌍",
        }
        kpi_items = list(kpis.items())
        cols = st.columns(4)
        for i, (label, value) in enumerate(kpi_items[:4]):
            cols[i].metric(f"{kpi_icons[label]} {label}", value)
        cols2 = st.columns(3)
        for i, (label, value) in enumerate(kpi_items[4:]):
            cols2[i].metric(f"{kpi_icons[label]} {label}", value)

# ════════════════════════════════════════════════════════════
# STEP 5 — VISUALIZATION
# ════════════════════════════════════════════════════════════
if current_step >= 5:
    with st.expander("📈 Step 5 — Visualization & Report", expanded=True):
        st.markdown("""<div class="explainer">
        💡 <strong>What's happening?</strong> Charts let you <em>see</em> patterns instantly. This is
        the final deliverable of any data pipeline.
        </div>""", unsafe_allow_html=True)

        # Chart 1 — Monthly Revenue
        st.markdown("#### 📅 Monthly Revenue Trend")
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=monthly["month"], y=monthly["revenue"],
            mode="lines+markers+text",
            line=dict(color="#f97316", width=3),
            marker=dict(size=10, color="#f97316"),
            text=[f"${v:,.0f}" for v in monthly["revenue"]],
            textposition="top center",
            textfont=dict(color="#f97316", size=12),
            name="Revenue",
        ))
        st.plotly_chart(chart_layout(fig1), use_container_width=True)

        # Chart 2 & 3 — Units + Transactions
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### 📦 Units Sold per Month")
            fig2 = go.Figure(go.Bar(
                x=monthly["month"], y=monthly["units"],
                marker_color="#6366f1",
                text=monthly["units"], textposition="outside",
            ))
            st.plotly_chart(chart_layout(fig2), use_container_width=True)
        with col_b:
            st.markdown("#### 🧾 Transactions per Month")
            fig3 = go.Figure(go.Bar(
                x=monthly["month"], y=monthly["transactions"],
                marker_color="#10b981",
                text=monthly["transactions"], textposition="outside",
            ))
            st.plotly_chart(chart_layout(fig3), use_container_width=True)

        # Chart 4 & 5 — Pie charts
        col_c, col_d = st.columns(2)
        with col_c:
            st.markdown("#### 🏆 Revenue by Product")
            fig4 = go.Figure(go.Pie(
                labels=by_product["name"], values=by_product["revenue"],
                marker_colors=COLORS[:len(by_product)], hole=0,
            ))
            fig4.update_traces(textinfo="label+percent", textfont_size=13)
            st.plotly_chart(chart_layout(fig4), use_container_width=True)
        with col_d:
            st.markdown("#### 🌍 Revenue by Region")
            fig5 = go.Figure(go.Pie(
                labels=by_region["name"], values=by_region["revenue"],
                marker_colors=COLORS[2:2+len(by_region)], hole=0.4,
            ))
            fig5.update_traces(textinfo="label+percent", textfont_size=13)
            st.plotly_chart(chart_layout(fig5), use_container_width=True)

        # Chart 6 — Grouped Bar
        st.markdown("#### 📊 Revenue by Product Each Month")
        fig6 = go.Figure()
        for i, prod in enumerate(["Laptop", "Phone", "Tablet"]):
            product_monthly = (
                clean_df[clean_df["product"] == prod]
                .groupby("month")["total"].sum()
                .reindex(monthly["month"].tolist(), fill_value=0)
                .reset_index()
            )
            fig6.add_trace(go.Bar(
                name=prod,
                x=product_monthly["month"],
                y=product_monthly["total"].round(2),
                marker_color=COLORS[i],
            ))
        fig6.update_layout(barmode="group")
        st.plotly_chart(chart_layout(fig6), use_container_width=True)

        # What You Learned
        st.divider()
        st.markdown("### 🎓 What You Learned")
        learned = [
            ("📥", "Ingestion",       "Load raw data from any source — CSV, database, or API."),
            ("🧹", "Cleaning",        "Fix nulls, remove invalid rows, standardise formats."),
            ("⚙️",  "Transformation", "Aggregate and reshape data into useful summaries."),
            ("📊", "Analysis",        "Calculate KPIs and surface meaningful business insights."),
            ("📈", "Visualization",   "Turn numbers into charts anyone can understand instantly."),
        ]
        for icon, step_name, desc in learned:
            st.markdown(
                f'<div style="display:flex;gap:12px;padding:10px 0;'
                f'border-bottom:1px solid #1f2937;font-size:14px;">'
                f'<span style="font-size:18px;">{icon}</span>'
                f'<span style="color:#6366f1;font-weight:700;min-width:120px;">{step_name}</span>'
                f'<span style="color:#9ca3af;">{desc}</span></div>',
                unsafe_allow_html=True,
            )
