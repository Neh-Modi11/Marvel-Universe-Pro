"""
Marvel Universe Pro — Executive Dark Dashboard
100% Python (Streamlit + Pandas + Plotly)
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data.marvel_dataset import CHARACTERS, COMICS, MOVIES, SERIES
from utils.storage import load_store, toggle_item

# ---------------------------------------------------------------------------
# Configuration & Mature Executive Dark Theme Styling
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Marvel Universe Pro | Archive & Analytics",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "store" not in st.session_state:
    st.session_state.store = load_store()

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(160deg, #0A0C10 0%, #0E121B 55%, #090B0F 100%);
            color: #E6E9EF;
        }
        [data-testid="stSidebar"] {
            background-color: #0D1017;
            border-right: 1px solid rgba(212, 175, 55, 0.14);
        }
        .brand-eyebrow {
            color: #D4AF37;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 2.2px;
            text-transform: uppercase;
        }
        .hero-panel {
            background: linear-gradient(135deg, #12161F 0%, #191D29 60%, #1B1519 100%);
            border: 1px solid rgba(212, 175, 55, 0.25);
            border-radius: 12px;
            padding: 1.9rem 2.2rem;
            margin-bottom: 1.4rem;
        }
        .hero-title {
            font-size: 2.15rem;
            font-weight: 700;
            color: #F5F7FA;
            margin: 0.35rem 0 0.5rem 0;
            letter-spacing: -0.4px;
        }
        .hero-desc {
            color: #A0AEC0;
            font-size: 0.96rem;
            max-width: 800px;
            line-height: 1.6;
        }
        .kpi-card {
            background: #12161F;
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-top: 2px solid #D4AF37;
            border-radius: 10px;
            padding: 1rem 1.2rem;
        }
        .kpi-value {
            font-size: 1.75rem;
            font-weight: 700;
            color: #F5F7FA;
            line-height: 1.15;
        }
        .kpi-label {
            font-size: 0.76rem;
            color: #8B95A5;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 0.25rem;
        }
        .item-card {
            background: #12161F;
            border: 1px solid rgba(255, 255, 255, 0.07);
            border-radius: 10px;
            padding: 1.1rem 1.25rem;
            margin-bottom: 0.6rem;
        }
        .item-title {
            font-size: 1.05rem;
            font-weight: 600;
            color: #F5F7FA;
            margin-bottom: 0.25rem;
        }
        .item-meta {
            font-size: 0.8rem;
            color: #8B95A5;
            margin-bottom: 0.5rem;
        }
        .item-body {
            font-size: 0.88rem;
            color: #CBD5E1;
            line-height: 1.48;
            min-height: 52px;
        }
        .tag {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 0.72rem;
            font-weight: 600;
            margin-right: 6px;
            background: rgba(255, 255, 255, 0.06);
            color: #CBD5E1;
        }
        .tag-gold {
            background: rgba(212, 175, 55, 0.14);
            color: #E2C56A;
            border: 1px solid rgba(212, 175, 55, 0.35);
        }
        .tag-crimson {
            background: rgba(185, 28, 28, 0.18);
            color: #F87171;
            border: 1px solid rgba(185, 28, 28, 0.4);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

df_movies = pd.DataFrame(MOVIES)
df_comics = pd.DataFrame(COMICS)
df_series = pd.DataFrame(SERIES)

# ---------------------------------------------------------------------------
# Sidebar Navigation
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand-eyebrow">MARVEL ARCHIVE</div>', unsafe_allow_html=True)
    st.markdown("## Universe Pro")
    st.caption("Python • Streamlit • Pandas • Plotly")
    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Executive Overview",
            "MCU Films Catalog",
            "Series & Animation",
            "Comics Library",
            "Characters & Power Lab",
            "Box Office & Analytics",
            "Watchlist & Reading List",
            "Dataset Export",
        ],
    )

    st.divider()
    query = st.text_input("Global Search", placeholder="Doomsday, Hickman, Russo...")
    total_saved = (
        len(st.session_state.store.get("movies", []))
        + len(st.session_state.store.get("comics", []))
        + len(st.session_state.store.get("series", []))
    )
    watched_cnt = len(st.session_state.store.get("watched", []))
    st.caption(f"Saved Items: **{total_saved}**  |  Watched Films: **{watched_cnt}/{len(MOVIES)}**")


# ---------------------------------------------------------------------------
# Card Components
# ---------------------------------------------------------------------------
def movie_card(mv: dict, col):
    with col:
        saved = mv["id"] in st.session_state.store.get("movies", [])
        watched = mv["id"] in st.session_state.store.get("watched", [])
        status_cls = "tag-gold" if mv["status"] in ("In Theaters", "Filming") else "tag"
        rating_str = f"★ {mv['rating']:.1f}" if mv["rating"] > 0 else "Upcoming"
        bo_str = f"${mv['box_office_m']:,.1f}M" if mv["box_office_m"] > 0 else "TBD"
        st.markdown(
            f"""
            <div class="item-card">
                <div class="item-title">{mv['title']}</div>
                <div class="item-meta">
                    <span class="tag tag-crimson">{mv['phase']}</span>
                    <span class="tag {status_cls}">{mv['status']}</span>
                    <span>{rating_str} • {mv['release_date']}</span>
                </div>
                <div class="item-body">{mv['synopsis']}</div>
                <div class="item-meta" style="margin-top:8px;">
                    <b>Director:</b> {mv['director']} &nbsp;|&nbsp; <b>Box Office:</b> {bo_str}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        b1, b2 = st.columns(2)
        if b1.button("Remove Saved" if saved else "+ Save", key=f"sv_{mv['id']}", use_container_width=True):
            st.session_state.store = toggle_item(st.session_state.store, "movies", mv["id"])
            st.rerun()
        if b2.button("✓ Watched" if watched else "Mark Watched", key=f"wt_{mv['id']}", use_container_width=True):
            st.session_state.store = toggle_item(st.session_state.store, "watched", mv["id"])
            st.rerun()


def comic_card(cm: dict, col):
    with col:
        saved = cm["id"] in st.session_state.store.get("comics", [])
        st.markdown(
            f"""
            <div class="item-card">
                <div class="item-title">{cm['title']}</div>
                <div class="item-meta">
                    <span class="tag tag-gold">{cm['era']}</span>
                    <span class="tag">{cm['issues']} Issues</span>
                    <span>★ {cm['rating']:.1f} • {cm['year']}</span>
                </div>
                <div class="item-body">{cm['synopsis']}</div>
                <div class="item-meta" style="margin-top:8px;">
                    <b>Writer:</b> {cm['writer']} &nbsp;|&nbsp; <b>Artist:</b> {cm['artist']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Remove from Reading List" if saved else "+ Add to Reading List", key=f"cm_{cm['id']}", use_container_width=True):
            st.session_state.store = toggle_item(st.session_state.store, "comics", cm["id"])
            st.rerun()


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
if page == "Executive Overview":
    st.markdown(
        """
        <div class="hero-panel">
            <div class="brand-eyebrow">MULTIVERSE ARCHIVE • DECEMBER 2026</div>
            <div class="hero-title">Marvel Universe Pro</div>
            <div class="hero-desc">
                A unified Python repository indexing the Marvel Cinematic Universe across Phases 1–7,
                live-action and animated series, major Marvel Comics events through 2026, character power grids,
                and interactive box-office analytics.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_bo_b = df_movies["box_office_m"].sum() / 1000.0
    released_movies = df_movies[df_movies["rating"] > 0]
    avg_rating = released_movies["rating"].mean()

    k1, k2, k3, k4 = st.columns(4)
    kpis = [
        ("MCU Films Indexed", f"{len(MOVIES)}", k1),
        ("Cumulative Box Office", f"${total_bo_b:.2f}B", k2),
        ("Avg Released Rating", f"{avg_rating:.2f} / 10", k3),
        ("Comic Events Indexed", f"{len(COMICS)}", k4),
    ]
    for label, val, col in kpis:
        col.markdown(
            f'<div class="kpi-card"><div class="kpi-value">{val}</div><div class="kpi-label">{label}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("### Highlighted Phase 6 & Current Releases")
    c_cols = st.columns(3)
    for idx, mv in enumerate([m for m in MOVIES if m["id"] in ("m-doomsday", "m-bnd", "m-sw")]):
        movie_card(mv, c_cols[idx])

    st.markdown("### Major 2025–2026 Comics Events")
    cm_cols = st.columns(3)
    for idx, cm in enumerate(COMICS[:3]):
        comic_card(cm, cm_cols[idx])

elif page == "MCU Films Catalog":
    st.title("MCU Films Catalog")
    f1, f2, f3 = st.columns([1.6, 1.4, 1.4])
    phase_sel = f1.selectbox("Phase", ["All"] + list(dict.fromkeys(m["phase"] for m in MOVIES)))
    status_sel = f2.selectbox("Status", ["All"] + sorted(list({m["status"] for m in MOVIES})))
    sort_sel = f3.selectbox("Sort By", ["Release Date (Newest)", "Release Date (Oldest)", "Box Office (Highest)", "Rating (Highest)"])

    items = MOVIES
    if phase_sel != "All":
        items = [m for m in items if m["phase"] == phase_sel]
    if status_sel != "All":
        items = [m for m in items if m["status"] == status_sel]
    if query:
        q = query.lower()
        items = [m for m in items if q in m["title"].lower() or q in m["director"].lower() or q in m["synopsis"].lower()]

    if sort_sel == "Release Date (Newest)":
        items = sorted(items, key=lambda x: x["release_date"], reverse=True)
    elif sort_sel == "Release Date (Oldest)":
        items = sorted(items, key=lambda x: x["release_date"])
    elif sort_sel == "Box Office (Highest)":
        items = sorted(items, key=lambda x: x["box_office_m"], reverse=True)
    else:
        items = sorted(items, key=lambda x: x["rating"], reverse=True)

    st.caption(f"Showing **{len(items)}** films")
    cols = st.columns(3)
    for i, mv in enumerate(items):
        movie_card(mv, cols[i % 3])

elif page == "Series & Animation":
    st.title("Marvel Television & Animation (Phase 6)")
    s_type = st.selectbox("Format", ["All", "Live-Action", "Animation"])
    filtered_s = SERIES if s_type == "All" else [s for s in SERIES if s["type"] == s_type]
    if query:
        q = query.lower()
        filtered_s = [s for s in filtered_s if q in s["title"].lower() or q in s["showrunner"].lower()]

    cols = st.columns(2)
    for i, s in enumerate(filtered_s):
        with cols[i % 2]:
            saved = s["id"] in st.session_state.store.get("series", [])
            st.markdown(
                f"""
                <div class="item-card">
                    <div class="item-title">{s['title']}</div>
                    <div class="item-meta">
                        <span class="tag tag-gold">{s['type']}</span>
                        <span class="tag">{s['status']}</span>
                        <span>Season {s['seasons']} • {s['episodes']} Episodes</span>
                    </div>
                    <div class="item-meta">
                        <b>Premiere:</b> {s['release_date']} &nbsp;|&nbsp; <b>Showrunner:</b> {s['showrunner']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Remove Saved" if saved else "+ Save Series", key=f"sr_{s['id']}", use_container_width=True):
                st.session_state.store = toggle_item(st.session_state.store, "series", s["id"])
                st.rerun()

elif page == "Comics Library":
    st.title("Marvel Comics Events & Key Runs")
    f1, f2 = st.columns(2)
    era_sel = f1.selectbox("Era", ["All"] + list(dict.fromkeys(c["era"] for c in COMICS)))
    sort_sel = f2.selectbox("Sort By", ["Year (Newest)", "Rating (Highest)", "Issues (Most)"])

    items = COMICS if era_sel == "All" else [c for c in COMICS if c["era"] == era_sel]
    if query:
        q = query.lower()
        items = [c for c in items if q in c["title"].lower() or q in c["writer"].lower() or q in c["synopsis"].lower()]

    if sort_sel == "Year (Newest)":
        items = sorted(items, key=lambda x: x["year"], reverse=True)
    elif sort_sel == "Rating (Highest)":
        items = sorted(items, key=lambda x: x["rating"], reverse=True)
    else:
        items = sorted(items, key=lambda x: x["issues"], reverse=True)

    st.caption(f"Showing **{len(items)}** comic events & runs")
    cols = st.columns(3)
    for i, cm in enumerate(items):
        comic_card(cm, cols[i % 3])

elif page == "Characters & Power Lab":
    st.title("Characters & Power Grid Lab")
    names = [c["name"] for c in CHARACTERS]
    ca, cb = st.columns(2)
    primary_n = ca.selectbox("Primary Character", names, index=0)
    compare_n = cb.selectbox("Compare Against", ["None"] + names, index=2)

    p = next(c for c in CHARACTERS if c["name"] == primary_n)
    cmp = None if compare_n == "None" else next(c for c in CHARACTERS if c["name"] == compare_n)

    left, right = st.columns([1.1, 1.35])
    with left:
        st.markdown(
            f"""
            <div class="item-card" style="border-left: 3px solid {p['color']};">
                <div class="item-title" style="font-size:1.3rem;">{p['name']} ({p['real_name']})</div>
                <div class="item-meta">
                    <span class="tag tag-gold">{p['tier']}</span>
                    <span class="tag">{p['affiliation']}</span>
                </div>
                <p style="color:#CBD5E1; line-height:1.55;">{p['bio']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        for k, v in p["stats"].items():
            st.write(f"**{k}** — {v}/100")
            st.progress(v / 100)

    with right:
        cats = list(p["stats"].keys())
        fig = go.Figure()
        fig.add_trace(
            go.Scatterpolar(
                r=list(p["stats"].values()) + [list(p["stats"].values())[0]],
                theta=cats + [cats[0]],
                fill="toself",
                name=p["name"],
                line_color=p["color"],
            )
        )
        if cmp:
            fig.add_trace(
                go.Scatterpolar(
                    r=list(cmp["stats"].values()) + [list(cmp["stats"].values())[0]],
                    theta=cats + [cats[0]],
                    fill="toself",
                    name=cmp["name"],
                    line_color=cmp["color"],
                )
            )
        fig.update_layout(
            polar=dict(
                bgcolor="#12161F",
                radialaxis=dict(visible=True, range=[0, 100], gridcolor="rgba(255,255,255,0.1)"),
                angularaxis=dict(gridcolor="rgba(255,255,255,0.1)"),
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E6E9EF",
            height=450,
            title="Power Grid Comparison",
        )
        st.plotly_chart(fig, use_container_width=True)

elif page == "Box Office & Analytics":
    st.title("Box Office & Franchise Analytics")
    rel_df = df_movies[df_movies["box_office_m"] > 0].copy()

    c1, c2 = st.columns(2)
    with c1:
        fig_bo = px.bar(
            rel_df.groupby("phase", as_index=False)["box_office_m"].sum(),
            x="phase",
            y="box_office_m",
            color="phase",
            title="Total Box Office by Phase ($ Millions)",
            template="plotly_dark",
        )
        fig_bo.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#12161F", height=390, showlegend=False)
        st.plotly_chart(fig_bo, use_container_width=True)

    with c2:
        fig_sc = px.scatter(
            rel_df,
            x="budget_m",
            y="box_office_m",
            size="rating",
            color="phase",
            hover_name="title",
            title="Production Budget vs. Global Box Office ($M)",
            template="plotly_dark",
        )
        fig_sc.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#12161F", height=390)
        st.plotly_chart(fig_sc, use_container_width=True)

    fig_top = px.bar(
        rel_df.sort_values("box_office_m", ascending=False).head(12).sort_values("box_office_m", ascending=True),
        x="box_office_m",
        y="title",
        orientation="h",
        color="rating",
        color_continuous_scale="YlOrRd",
        title="Top 12 Highest-Grossing MCU Films ($ Millions)",
        template="plotly_dark",
    )
    fig_top.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#12161F", height=440)
    st.plotly_chart(fig_top, use_container_width=True)

elif page == "Watchlist & Reading List":
    st.title("My Watchlist & Reading List")
    t1, t2, t3 = st.tabs(["Saved Movies", "Saved Comics", "Watched Progress"])
    with t1:
        sm = [m for m in MOVIES if m["id"] in st.session_state.store.get("movies", [])]
        if not sm:
            st.info("No saved movies yet.")
        else:
            cols = st.columns(3)
            for i, mv in enumerate(sm):
                movie_card(mv, cols[i % 3])
    with t2:
        sc = [c for c in COMICS if c["id"] in st.session_state.store.get("comics", [])]
        if not sc:
            st.info("No saved comics yet.")
        else:
            cols = st.columns(3)
            for i, cm in enumerate(sc):
                comic_card(cm, cols[i % 3])
    with t3:
        pct = len(st.session_state.store.get("watched", [])) / max(len(MOVIES), 1)
        st.progress(pct)
        st.write(f"You have watched **{len(st.session_state.store.get('watched', []))} of {len(MOVIES)}** indexed MCU films ({pct*100:.1f}%).")

elif page == "Dataset Export":
    st.title("Repository Dataset Export")
    st.write("Download the clean datasets directly as CSV files for notebooks, dashboards, or further research.")
    d1, d2, d3 = st.columns(3)
    d1.download_button("Download Movies CSV", df_movies.to_csv(index=False).encode("utf-8"), "marvel_movies.csv", "text/csv", use_container_width=True)
    d2.download_button("Download Series CSV", df_series.to_csv(index=False).encode("utf-8"), "marvel_series.csv", "text/csv", use_container_width=True)
    d3.download_button("Download Comics CSV", df_comics.to_csv(index=False).encode("utf-8"), "marvel_comics.csv", "text/csv", use_container_width=True)

    st.markdown("### Movies Preview")
    st.dataframe(df_movies, use_container_width=True)
