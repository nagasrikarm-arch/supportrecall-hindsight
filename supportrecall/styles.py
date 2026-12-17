"""Shared visual styling for the Streamlit app."""

import streamlit as st


def apply_styles() -> None:
    st.markdown(
        """
        <style>
        :root {
            --sr-ink: #25283a;
            --sr-muted: #73788b;
            --sr-border: #e8e9f0;
            --sr-purple: #7359c8;
            --sr-purple-soft: #f3f0fb;
            --sr-blue: #4c78bd;
            --sr-blue-soft: #edf4fc;
            --sr-bg: #ffffff;
        }
        .stApp { background: var(--sr-bg); color: var(--sr-ink); }
        [data-testid="stHeader"] { background: rgba(247,248,251,.94); }
        [data-testid="stSidebar"] { background: #fff; border-right: 1px solid var(--sr-border); }
        [data-testid="stSidebar"] > div:first-child { padding-top: 1.15rem; }
        h1, h2, h3, h4, p, label { color: var(--sr-ink); }
        h1 { letter-spacing: -.035em; }
        .sr-brand { display:flex; align-items:center; gap:.65rem; margin:.1rem 0 1.3rem; }
        .sr-brand-mark { width:2.35rem;height:2.35rem;border-radius:.8rem;background:var(--sr-purple-soft);color:var(--sr-purple);display:grid;place-items:center;font-weight:800;font-size:1.05rem; }
        .sr-brand-name { font-size:1.12rem;font-weight:760;letter-spacing:-.025em;color:var(--sr-ink); }
        .sr-brand-caption { color:var(--sr-muted);font-size:.74rem;margin-top:.08rem; }
        .sr-card { background:#fff;border:1px solid var(--sr-border);border-radius:1rem;padding:1.05rem 1.1rem;box-shadow:0 2px 8px rgba(29,35,63,.025); }
        .sr-card + .sr-card { margin-top:.75rem; }
        .sr-eyebrow { color:var(--sr-muted);font-size:.72rem;font-weight:700;letter-spacing:.075em;text-transform:uppercase; }
        .sr-muted { color:var(--sr-muted);font-size:.84rem; }
        .sr-title { font-size:1.45rem;font-weight:760;letter-spacing:-.035em;margin:.1rem 0 .18rem; }
        .sr-customer { display:flex;align-items:center;gap:.8rem; }
        .sr-avatar { min-width:2.55rem;width:2.55rem;height:2.55rem;border-radius:.85rem;background:var(--sr-blue-soft);display:grid;place-items:center;color:var(--sr-blue);font-weight:750; }
        .sr-ticket-id { color:var(--sr-purple);font-weight:720;font-size:.74rem; }
        .sr-ticket-title { font-weight:650;margin:.18rem 0; }
        .sr-pill { display:inline-block;border-radius:999px;padding:.2rem .55rem;background:#eef7f1;color:#32784c;font-size:.72rem;font-weight:700; }
        .sr-pill-muted { display:inline-block;border-radius:999px;padding:.2rem .55rem;background:#f0f1f5;color:#656b7d;font-size:.72rem;font-weight:650; }
        .sr-status { display:flex;align-items:center;gap:.55rem;background:#fff8ed;border:1px solid #f3dfbd;border-radius:.8rem;padding:.72rem .8rem;color:#79551c;font-size:.81rem; }
        .sr-status-dot { width:.55rem;height:.55rem;border-radius:50%;background:#d59a3a;flex:none; }
        .sr-memory-item { border-left:3px solid #d5c9f3;padding:.15rem 0 .15rem .75rem;margin:.75rem 0; }
        .sr-step { display:flex;align-items:flex-start;gap:.6rem;margin:.7rem 0;color:var(--sr-muted);font-size:.83rem; }
        .sr-step-icon { color:var(--sr-purple);font-weight:800; }
        .sr-chat-note { border:1px dashed #d7d9e4;background:#fff;border-radius:.85rem;padding:.9rem;color:var(--sr-muted);font-size:.82rem; }
        .sr-profile-mark { height:4rem;width:4rem;border-radius:1.2rem;background:var(--sr-purple-soft);display:grid;place-items:center;color:var(--sr-purple);font-size:1.35rem;font-weight:800; }
        div.stButton > button { border-radius:.7rem;font-weight:650; }
        div.stButton > button[kind="primary"] { background:var(--sr-purple);border-color:var(--sr-purple); }
        [data-testid="stChatInput"] { border-color:#dfe1eb; }
        @media (max-width: 900px) { .sr-card { padding:.9rem; } }
        </style>
        """,
        unsafe_allow_html=True,
    )
