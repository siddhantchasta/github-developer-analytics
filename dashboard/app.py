# ==========================================
# GitHub Developer Intelligence Dashboard
# Professional UI Version
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="GitHub Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM STYLING ----------------
st.markdown("""
<style>
    /* Main app background */
    .stApp {
        background: #f7f9fc;
        color: #1f2937;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
        border-right: 1px solid #e5e7eb;
    }

    /* Titles */
    h1, h2, h3 {
        color: #111827 !important;
        font-weight: 800 !important;
        letter-spacing: -0.03em;
    }

    /* Subtitle text */
    .subtle-text {
        color: #6b7280;
        font-size: 0.98rem;
        margin-top: -0.4rem;
        margin-bottom: 0.8rem;
    }

    /* KPI cards */
    .kpi-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 18px;
        padding: 18px 20px;
        box-shadow: 0 4px 18px rgba(15, 23, 42, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
    }
    .kpi-label {
        font-size: 0.85rem;
        color: #6b7280;
        margin-bottom: 8px;
        font-weight: 600;
    }
    .kpi-value {
        font-size: 2rem;
        line-height: 1.1;
        color: #111827;
        font-weight: 800;
    }

    /* Section spacing */
    .section-space {
        margin-top: 1.2rem;
    }

    /* Dataframe container */
    .dataframe-container {
        background: white;
        border-radius: 16px;
        padding: 10px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 18px rgba(15, 23, 42, 0.04);
    }

    /* Sidebar header */
    .sidebar-title {
        font-size: 1.15rem;
        font-weight: 800;
        color: #111827;
        margin-bottom: 0.2rem;
    }
    .sidebar-desc {
        color: #6b7280;
        font-size: 0.9rem;
        margin-bottom: 1rem;
    }

    /* Hide Streamlit footer/menu */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
                
        *:focus {
        outline: none !important;
        box-shadow: none !important;
    }

    /* Specifically for selectbox + inputs */
    div[data-baseweb="select"] > div {
        border: 1px solid #e5e7eb !important;
        border-radius: 10px !important;
    }

    /* On focus → use subtle blue instead of red */
    div[data-baseweb="select"] > div:focus-within {
        border: 1px solid #2563eb !important;
        box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15) !important;
    }

    /* Remove weird red glow from all inputs */
    input:focus, textarea:focus {
        outline: none !important;
        box-shadow: none !important;
    }

    /* Optional: cleaner dropdown hover */
    li[role="option"]:hover {
        background: #f1f5f9 !important;
        border-radius: 6px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("GitHub Developer Intelligence Dashboard")
st.markdown(
    "<div class='subtle-text'>Analyze GitHub repositories to understand trends, growth, and ecosystem insights.</div>",
    unsafe_allow_html=True
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/processed/github_cleaned.csv")

# Clean column types safely
for col in ["stars", "stars_per_year", "repo_age_years"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df["language"] = df["language"].fillna("Unknown")
df["name"] = df["name"].fillna("Unnamed Repo")

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("<div class='sidebar-title'>Filters</div>", unsafe_allow_html=True)
st.sidebar.markdown("<div class='sidebar-desc'>Refine the dashboard by language.</div>", unsafe_allow_html=True)

language_options = ["All"] + sorted(df["language"].dropna().unique().tolist())

selected_language = st.sidebar.selectbox(
    "Select Language",
    language_options
)

filtered_df = df.copy()
if selected_language != "All":
    filtered_df = filtered_df[filtered_df["language"] == selected_language].copy()

# ---------------- KPI METRICS ----------------
total_repos = len(filtered_df)
total_stars = int(filtered_df["stars"].fillna(0).sum())
avg_growth = filtered_df["stars_per_year"].dropna().mean()
avg_growth = 0 if pd.isna(avg_growth) else avg_growth

kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Repositories</div>
        <div class="kpi-value">{total_repos:,}</div>
    </div>
    """, unsafe_allow_html=True)

with kpi2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Stars</div>
        <div class="kpi-value">{total_stars:,}</div>
    </div>
    """, unsafe_allow_html=True)

with kpi3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Avg Growth (Stars/Year)</div>
        <div class="kpi-value">{avg_growth:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='section-space'></div>", unsafe_allow_html=True)
st.divider()

# ---------------- PLOTLY THEME ----------------
PLOTLY_TEMPLATE = "plotly_white"
PRIMARY_BLUE = "#2563eb"
SECONDARY_TEAL = "#0f766e"
ACCENT_PURPLE = "#7c3aed"
ACCENT_ORANGE = "#ea580c"

# ---------------- LANGUAGE INSIGHTS ----------------
st.subheader("Language Insights")

lang = (
    filtered_df.groupby("language", as_index=False)["stars"]
    .sum()
    .sort_values(by="stars", ascending=False)
    .head(10)
)

fig1 = px.bar(
    lang,
    x="language",
    y="stars",
    title=None,
    color="stars",
    color_continuous_scale=["#dbeafe", "#60a5fa", "#2563eb", "#1d4ed8"],
)

fig1.update_layout(
    template=PLOTLY_TEMPLATE,
    height=430,
    margin=dict(l=20, r=20, t=20, b=20),
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_colorbar=dict(title="Stars"),
    xaxis_title="Language",
    yaxis_title="Stars",
    font=dict(size=13, color="#111827"),
)
fig1.update_traces(
    marker_line_width=0,
    hovertemplate="<b>%{x}</b><br>Stars: %{y:,.0f}<extra></extra>"
)
fig1.update_xaxes(
    showgrid=False,
    tickangle=0,
    categoryorder="total descending"
)
fig1.update_yaxes(gridcolor="#e5e7eb", zerolinecolor="#e5e7eb")

st.plotly_chart(fig1, use_container_width=True)

# ---------------- GROWTH ANALYSIS ----------------
st.subheader("Growth Analysis")

fast = (
    filtered_df[filtered_df["repo_age_years"] > 0.5]
    .sort_values(by="stars_per_year", ascending=False)
    .head(10)
)

fig2 = px.bar(
    fast,
    x="name",
    y="stars_per_year",
    title=None,
    color="stars_per_year",
    color_continuous_scale=["#ede9fe", "#a78bfa", "#7c3aed", "#4c1d95"]
)

fig2.update_layout(
    template=PLOTLY_TEMPLATE,
    height=430,
    margin=dict(l=20, r=20, t=20, b=20),
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_colorbar=dict(title="Stars/Year"),
    xaxis_title="Repository",
    yaxis_title="Stars per Year",
    font=dict(size=13, color="#111827"),
)
fig2.update_traces(
    marker_line_width=0,
    hovertemplate="<b>%{x}</b><br>Stars/Year: %{y:,.0f}<extra></extra>"
)
fig2.update_xaxes(
    tickangle=-35,
    showgrid=False
)
fig2.update_yaxes(gridcolor="#e5e7eb", zerolinecolor="#e5e7eb")

st.plotly_chart(fig2, use_container_width=True)

# ---------------- GROWTH VS POPULARITY ----------------
st.subheader("Growth vs Popularity")

sample_size = min(100, len(filtered_df))
sample_df = filtered_df.sample(sample_size, random_state=42) if sample_size > 0 else filtered_df

fig3 = px.scatter(
    sample_df,
    x="repo_age_years",
    y="stars",
    size="stars_per_year",
    color="language",
    opacity=0.78,
    size_max=28,

    hover_data={
        "name": True,
        "language": True,
        "stars_per_year": ":,.0f",
        "repo_age_years": ":.1f",
        "stars": ":,.0f"
    },

    color_discrete_sequence=[
        "#2563eb", "#0f766e", "#7c3aed", "#ea580c", "#db2777",
        "#16a34a", "#0891b2", "#f59e0b", "#4f46e5", "#64748b"
    ]
)

fig3.update_layout(
    template=PLOTLY_TEMPLATE,
    height=480,
    margin=dict(l=20, r=20, t=20, b=20),
    paper_bgcolor="white",
    plot_bgcolor="white",
    legend_title_text="Language",
    xaxis_title="Repo Age (Years)",
    yaxis_title="Stars",
    font=dict(size=13, color="#111827"),
)

fig3.update_xaxes(gridcolor="#e5e7eb", zerolinecolor="#e5e7eb")
fig3.update_yaxes(gridcolor="#e5e7eb", zerolinecolor="#e5e7eb")

st.plotly_chart(fig3, use_container_width=True)

# ---------------- TOP REPOSITORIES ----------------
st.subheader("Top Repositories")

top = (
    filtered_df.sort_values(by="stars", ascending=False)
    .head(10)[["name", "language", "stars"]]
    .copy()
)

top["stars"] = top["stars"].fillna(0).astype(int)

st.markdown("<div class='dataframe-container'>", unsafe_allow_html=True)
st.dataframe(
    top,
    use_container_width=True,
    hide_index=True,
    column_config={
        "name": st.column_config.TextColumn("Repository Name", width="medium"),
        "language": st.column_config.TextColumn("Language", width="small"),
        "stars": st.column_config.NumberColumn("Stars", format="%d")
    }
)
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- KEY INSIGHTS ----------------
st.divider()
st.subheader("Key Insights")

insights = [
    "Python and JavaScript dominate the GitHub ecosystem.",
    "AI-related repositories show extremely high growth rates.",
    "New repositories often grow quickly before stabilizing.",
    "High-growth repositories often signal emerging technology trends."
]

for insight in insights:
    st.markdown(f"• {insight}")