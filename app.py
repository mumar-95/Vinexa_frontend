"""
VINEXA Health ATM — Interactive Streamlit web application.

Built from the 16-screen design deck as the functional/UI reference.
This is a real app (widgets + flows), not a slideshow of PDF screenshots.
"""

from __future__ import annotations

import streamlit as st

from components import go, init_state
from screens.admin import screen_admin
from screens.clinician import (
    screen_adjudication,
    screen_login,
    screen_provenance,
    screen_queue,
    screen_signoff,
    screen_workspace,
)
from screens.patient import (
    screen_camera,
    screen_consent,
    screen_fallback,
    screen_summary,
    screen_thanks,
    screen_triage,
    screen_vitals,
    screen_voice,
    screen_welcome,
)
from theme import inject_css

st.set_page_config(
    page_title="VINEXA Health ATM",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_css()
init_state()


def screen_home() -> None:
    st.markdown(
        """
<div style="text-align:center;padding:1.25rem 0 .5rem;">
  <div style="display:inline-flex;align-items:center;gap:.6rem;">
    <div class="vx-logo" style="width:48px;height:48px;font-size:1.35rem;">V</div>
    <div style="text-align:left;">
      <h1 style="margin:0;color:#002D5B;">VINEXA™ Health ATM</h1>
      <p class="vx-muted" style="margin:0;">Interactive web app based on the 16-screen design deck</p>
    </div>
  </div>
</div>""",
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3, gap="large")
    with c1:
        st.markdown(
            '<div class="vx-home-card"><div style="font-size:2.4rem;">🏥</div><h3>Patient Kiosk</h3>'
            '<p class="vx-muted">Screens 01–09 · Welcome through session wipe (+ fallback)</p></div>',
            unsafe_allow_html=True,
        )
        if st.button("Start Patient Journey →", type="primary", use_container_width=True, key="home_p"):
            go("s01")
    with c2:
        st.markdown(
            '<div class="vx-home-card"><div style="font-size:2.4rem;">👨‍⚕️</div><h3>Clinician Portal</h3>'
            '<p class="vx-muted">Screens 10, 12–16 · Login, queue, review, adjudication, sign-off</p></div>',
            unsafe_allow_html=True,
        )
        if st.button("Open Clinician Portal →", type="primary", use_container_width=True, key="home_c"):
            go("s12")
    with c3:
        st.markdown(
            '<div class="vx-home-card"><div style="font-size:2.4rem;">🛡️</div><h3>Admin Dashboard</h3>'
            '<p class="vx-muted">Screen 11 · Devices, latency, audit trail</p></div>',
            unsafe_allow_html=True,
        )
        if st.button("Open Admin Console →", type="primary", use_container_width=True, key="home_a"):
            go("s11")

    with st.expander("Jump to any screen"):
        labels = {
            "s01": "01 Welcome", "s02": "02 Consent", "s03": "03 Voice", "s04": "04 Camera",
            "s05": "05 Triage", "s06": "06 Vitals", "s07": "07 Summary", "s08": "08 Thank You",
            "s09": "09 Fallback", "s10": "10 Workspace", "s11": "11 Admin", "s12": "12 Login",
            "s13": "13 Queue", "s14": "14 Provenance", "s15": "15 Adjudication", "s16": "16 Sign-Off",
        }
        cols = st.columns(4)
        for i, (key, label) in enumerate(labels.items()):
            with cols[i % 4]:
                if st.button(label, key=f"jump_{key}", use_container_width=True):
                    go(key)


SCREENS = {
    "home": screen_home,
    "s01": screen_welcome,
    "s02": screen_consent,
    "s03": screen_voice,
    "s04": screen_camera,
    "s05": screen_triage,
    "s06": screen_vitals,
    "s07": screen_summary,
    "s08": screen_thanks,
    "s09": screen_fallback,
    "s10": screen_workspace,
    "s11": screen_admin,
    "s12": screen_login,
    "s13": screen_queue,
    "s14": screen_provenance,
    "s15": screen_adjudication,
    "s16": screen_signoff,
}


def main() -> None:
    SCREENS.get(st.session_state.get("screen", "home"), screen_home)()


main()
