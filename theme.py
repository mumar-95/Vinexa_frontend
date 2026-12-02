"""Interactive VINEXA app theme (design-deck colors)."""

import streamlit as st

NAVY = "#002D5B"
TEAL = "#00A8B5"
TEAL_DARK = "#008C98"
BG = "#F0F4F8"
BORDER = "#E2E8F0"
MUTED = "#64748B"


def inject_css() -> None:
    st.markdown(
        f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');
html, body, [class*="css"] {{ font-family: 'DM Sans', sans-serif; }}
.stApp {{ background: linear-gradient(180deg, {BG} 0%, #E8EEF5 100%); }}
[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{ padding-top: 1rem !important; padding-bottom: 2rem !important; max-width: 1280px; }}

.vx-header {{
  display:flex; align-items:center; justify-content:space-between; gap:1rem;
  padding:.75rem 1.25rem; background:{NAVY}; border-radius:12px; color:#fff; margin-bottom:.85rem;
}}
.vx-header.light {{
  background:#fff; color:{NAVY}; border:1px solid {BORDER}; box-shadow:0 1px 3px rgba(0,0,0,.06);
}}
.vx-brand {{ display:flex; align-items:center; gap:.65rem; }}
.vx-logo {{
  width:36px; height:36px; border-radius:10px;
  background:linear-gradient(135deg,{TEAL},#26C6DA);
  display:flex; align-items:center; justify-content:center; font-weight:700; color:#fff;
}}
.vx-brand h1 {{ margin:0; font-size:1.15rem; font-weight:700; }}
.vx-brand p {{ margin:0; font-size:.7rem; opacity:.85; text-transform:uppercase; letter-spacing:.04em; }}
.vx-meta {{ display:flex; flex-wrap:wrap; gap:.45rem; font-size:.78rem; }}
.vx-chip {{
  padding:.2rem .65rem; border-radius:999px; background:rgba(255,255,255,.12);
  border:1px solid rgba(255,255,255,.2); font-size:.75rem;
}}
.vx-header.light .vx-chip {{ background:{BG}; border-color:{BORDER}; color:{MUTED}; }}

.vx-stepper {{
  display:flex; gap:.25rem; padding:.85rem 1rem; background:#fff; border-radius:12px;
  border:1px solid {BORDER}; margin-bottom:.85rem; overflow-x:auto;
}}
.vx-step {{ flex:1; text-align:center; min-width:68px; }}
.vx-step-dot {{
  width:28px; height:28px; border-radius:50%; margin:0 auto .35rem;
  display:flex; align-items:center; justify-content:center; font-size:.75rem; font-weight:700;
  background:{BORDER}; color:{MUTED};
}}
.vx-step.done .vx-step-dot {{ background:{TEAL}; color:#fff; }}
.vx-step.active .vx-step-dot {{ background:{NAVY}; color:#fff; box-shadow:0 0 0 3px rgba(0,168,181,.35); }}
.vx-step-label {{ font-size:.68rem; color:{MUTED}; }}
.vx-step.active .vx-step-label {{ color:{NAVY}; font-weight:600; }}

.vx-card {{
  background:#fff; border:1px solid {BORDER}; border-radius:14px; padding:1.15rem;
  box-shadow:0 2px 8px rgba(0,45,91,.04); margin-bottom:.75rem;
}}
.vx-card-title {{
  font-size:.95rem; font-weight:700; color:{NAVY}; margin:0 0 .5rem;
  text-transform:uppercase; letter-spacing:.03em;
}}
.vx-section-bar {{
  background:{NAVY}; color:#fff; padding:.55rem .9rem; border-radius:10px 10px 0 0;
  font-weight:600; font-size:.85rem; margin:-1.15rem -1.15rem 1rem -1.15rem;
}}
.vx-pill {{
  display:inline-block; padding:.15rem .55rem; border-radius:999px;
  font-size:.72rem; font-weight:600; margin:.1rem;
}}
.vx-pill.confirmed {{ background:#DBEAFE; color:#1D4ED8; }}
.vx-pill.unknown {{ background:#F1F5F9; color:#64748B; }}
.vx-pill.denied {{ background:#FEE2E2; color:#B91C1C; }}
.vx-pill.success,.vx-pill.ready {{ background:#DCFCE7; color:#166534; }}
.vx-pill.urgent {{ background:#FEE2E2; color:#B91C1C; }}
.vx-pill.warn {{ background:#FEF3C7; color:#92400E; }}
.vx-pill.info {{ background:#E0F2FE; color:#0369A1; }}

.vx-banner {{ padding:.85rem 1rem; border-radius:12px; margin-bottom:.85rem; font-size:.9rem; }}
.vx-banner.success {{ background:#ECFDF5; border:1px solid #A7F3D0; color:#065F46; }}
.vx-banner.warn {{ background:#FFFBEB; border:1px solid #FCD34D; color:#92400E; }}
.vx-banner.info {{ background:#ECFEFF; border:1px solid #A5F3FC; color:#155E75; }}

.vx-metric {{ font-size:1.7rem; font-weight:700; color:{NAVY}; line-height:1.1; }}
.vx-muted {{ color:{MUTED}; font-size:.85rem; }}
.vx-home-card {{
  background:#fff; border:1px solid {BORDER}; border-radius:16px; padding:1.5rem;
  text-align:center; box-shadow:0 4px 16px rgba(0,45,91,.06);
}}
.vx-home-card h3 {{ color:{NAVY}; margin:.75rem 0 .4rem; }}
.vx-img {{
  width:100%; border-radius:14px; border:1px solid {BORDER}; background:#F5FBFC;
  object-fit:contain; max-height:380px;
}}
.vx-login-left {{
  background:linear-gradient(160deg,{NAVY},#014A7A); color:#fff; border-radius:16px; padding:1.5rem; min-height:480px;
}}
.vx-mic {{
  width:110px; height:110px; border-radius:50%; border:3px solid {TEAL}; margin:1rem auto;
  display:flex; align-items:center; justify-content:center; font-size:2.4rem; background:#E0F7FA;
  box-shadow:0 0 0 8px rgba(0,168,181,.15);
}}
div.stButton > button[kind="primary"],
div.stButton > button[data-testid="baseButton-primary"] {{
  background:linear-gradient(90deg,{TEAL},#0077A8) !important; border:none !important;
  color:#fff !important; font-weight:700 !important;
}}
div.stButton > button {{ border-radius:12px !important; min-height:2.55rem; }}
div[data-testid="stImage"] img {{
  object-fit:contain !important; width:100% !important; height:auto !important;
  max-height:380px; border-radius:12px;
}}

/* —— Welcome / Screen 01 —— */
.vx-welcome-header {{
  background: #fff;
  border: 1px solid {BORDER};
  border-radius: 14px;
  padding: .7rem 1rem;
  box-shadow: 0 2px 10px rgba(0,45,91,.05);
  display: flex;
  flex-direction: column;
  gap: .25rem;
  min-height: 74px;
  justify-content: center;
}}
.vx-welcome-header .vx-brand h1 {{
  margin: 0;
  font-size: 1.15rem;
  font-weight: 700;
  color: {NAVY};
}}
.vx-welcome-header .vx-brand p {{
  margin: 0;
  font-size: .62rem;
  color: {MUTED};
  text-transform: uppercase;
  letter-spacing: .04em;
  opacity: 1;
}}
.vx-welcome-site {{
  margin-top: .15rem;
  font-size: .78rem;
  color: {MUTED};
}}

.vx-doctor-card {{
  position: relative;
  background: #fff;
  border: 1px solid {BORDER};
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 6px 22px rgba(0,45,91,.07);
}}
.vx-doctor-card img {{
  display: block;
  width: 100%;
  height: auto;
  max-height: 480px;
  object-fit: cover;
  object-position: center top;
}}
.vx-speech-dyn {{
  position: absolute;
  top: 10%;
  right: 5%;
  left: 46%;
  background: #fff;
  border-radius: 16px;
  padding: .9rem 1rem;
  box-shadow: 0 8px 24px rgba(0,45,91,.14);
  color: {NAVY};
  z-index: 2;
}}
.vx-speech-dyn::before {{
  content: "";
  position: absolute;
  left: -9px;
  top: 40%;
  width: 16px;
  height: 16px;
  background: #fff;
  transform: rotate(45deg);
  box-shadow: -2px 2px 4px rgba(0,45,91,.05);
}}
.vx-speech-dyn strong {{
  display: block;
  font-size: .98rem;
  font-weight: 700;
  line-height: 1.3;
  margin-bottom: .3rem;
  position: relative;
  z-index: 1;
}}
.vx-speech-dyn p {{
  margin: 0;
  font-size: .84rem;
  font-weight: 400;
  color: #475569;
  line-height: 1.4;
  position: relative;
  z-index: 1;
}}

.vx-welcome-panel {{
  background: #fff;
  border: 1px solid {BORDER};
  border-radius: 18px;
  padding: 1.45rem 1.45rem 1.1rem;
  box-shadow: 0 6px 22px rgba(0,45,91,.07);
  margin-bottom: .55rem !important;
  min-height: 210px;
}}
.vx-welcome-panel .vx-eyebrow {{
  margin: 0 0 .4rem;
  font-size: .7rem;
  font-weight: 600;
  letter-spacing: .1em;
  text-transform: uppercase;
  color: {MUTED};
}}
.vx-welcome-panel h2 {{
  margin: 0 0 .45rem;
  font-size: 1.75rem;
  font-weight: 700;
  color: {NAVY};
  line-height: 1.2;
}}
.vx-welcome-panel .vx-sub {{
  margin: 0 0 .45rem;
  font-size: .95rem;
  font-weight: 600;
  color: {NAVY};
}}
.vx-welcome-panel .vx-features {{
  margin: 0 0 1.15rem;
  font-size: .84rem;
  color: {MUTED};
}}
.vx-welcome-panel .vx-lang-label {{
  margin: 0;
  font-size: .76rem;
  font-weight: 700;
  letter-spacing: .06em;
  text-transform: uppercase;
  color: {NAVY};
}}
.vx-welcome-duration {{
  margin: .55rem 0 0;
  text-align: center;
  font-size: .8rem;
  color: {MUTED};
}}
/* Tall START CHECKUP CTA */
button[kind="primary"][data-testid="baseButton-primary"] {{
  min-height: 3rem !important;
  font-size: 1rem !important;
  letter-spacing: .02em;
}}
.vx-welcome-foot-item {{
  display: flex;
  gap: .55rem;
  align-items: flex-start;
  background: #EEF2F6;
  border-radius: 12px;
  padding: .7rem .75rem;
  min-height: 64px;
  font-size: .72rem;
  color: #475569;
  line-height: 1.35;
}}
.vx-welcome-foot-item strong {{
  color: {NAVY};
  font-size: .78rem;
}}
.vx-welcome-foot-item.warn {{ color: #9A3412; }}
.vx-foot-ico {{ font-size: 1rem; line-height: 1.2; }}

/* Built-in interactive visuals (no document screenshots) */
.vx-hero-avatar {{
  background: linear-gradient(160deg, #E0F7FA 0%, #B2EBF2 55%, #E3F2FD 100%);
  border: 1px solid #B2EBF2; border-radius: 16px; padding: 1.75rem 1.25rem;
  min-height: 340px; text-align: center;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  position: relative; overflow: hidden;
}}
.vx-hero-avatar::before {{
  content: ""; position: absolute; inset: 12% 8%;
  border: 1px dashed rgba(0,168,181,.35); border-radius: 50%; pointer-events: none;
}}
.vx-hero-emoji {{ font-size: 6rem; line-height: 1; position: relative; z-index: 1; }}
.vx-speech {{
  position: relative; z-index: 1; margin-top: 1rem; background: #fff;
  border-radius: 14px; padding: .85rem 1rem; max-width: 280px;
  box-shadow: 0 4px 14px rgba(0,45,91,.08); color: {NAVY}; font-size: .92rem;
}}
.vx-frame-box {{
  background: #1e293b; border-radius: 14px; min-height: 260px; padding: 1rem;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  color: #e2e8f0; position: relative; border: 2px solid {TEAL};
}}
.vx-brackets {{
  width: 70%; max-width: 320px; aspect-ratio: 4/3; border: 2px dashed {TEAL};
  border-radius: 8px; display: flex; align-items: center; justify-content: center;
  color: #94a3b8; font-size: .85rem; text-align: center; padding: .75rem;
}}
.vx-mascot {{
  background: linear-gradient(180deg, #F0FDFF, #E8F4FC); border-radius: 16px;
  border: 1px solid {BORDER}; padding: 1.5rem; text-align: center; min-height: 220px;
}}
.vx-mascot-emoji {{ font-size: 5rem; line-height: 1; }}
.vx-login-panel {{
  background: linear-gradient(160deg, {NAVY} 0%, #014A7A 100%); color: #fff;
  border-radius: 16px; padding: 2rem; min-height: 520px;
}}
.vx-rash-card {{
  background: #fff; border: 1px solid {BORDER}; border-radius: 12px; padding: .75rem;
  text-align: center; min-height: 180px;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
}}
.vx-rash-card .big {{ font-size: 3.5rem; }}

</style>
        """,
        unsafe_allow_html=True,
    )
