"""Interactive admin dashboard — Screen 11."""

from __future__ import annotations

import streamlit as st

from components import banner, go, header, pill
from mock_data import AUDIT, DEVICES, DOCTOR, SESSION


def screen_admin() -> None:
    header(
        subtitle="ADMIN, OPERATIONS & AUDIT DASHBOARD | ATC HEALTH ATM NETWORK",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"], "LIVE • ALL SERVICES NORMAL", SESSION["datetime"]],
    )
    st.radio(
        "Admin section",
        ["Overview", "Device Status", "Audit Trail", "Performance & Latency", "Backup & Recovery", "System Config"],
        horizontal=True,
        index=1,
        label_visibility="collapsed",
    )
    k1, k2, k3, k4 = st.columns(4)
    for col, label, value, sub in [
        (k1, "System Uptime & Health", "99.94%", "Connected Kiosks: 12 / 12 Active"),
        (k2, "Avg Service Latency", "142 ms", "Speech · Rules · Device Ingestion"),
        (k3, "Total Audited Sessions", "3,482", "100% Traceable"),
        (k4, "Backup & Restore", "100%", "Last drill verified"),
    ]:
        with col:
            st.markdown(
                f"<div class='vx-card'><div class='vx-muted'>{label}</div>"
                f"<div class='vx-metric'>{value}</div><p class='vx-muted'>{sub}</p></div>",
                unsafe_allow_html=True,
            )

    left, right = st.columns([1.7, 1], gap="large")
    with left:
        st.markdown("#### Connected ATC Health ATM Device Readiness")
        rows = [DEVICES[i : i + 4] for i in range(0, len(DEVICES), 4)]
        for row in rows:
            cols = st.columns(4)
            for col, name in zip(cols, row):
                with col:
                    st.markdown(
                        f"<div class='vx-card' style='min-height:110px;'><strong>{name}</strong><br/>"
                        f"{pill('ONLINE • READY', 'success')}<br/>{pill('FUNCTIONAL', 'ready')}</div>",
                        unsafe_allow_html=True,
                    )
    with right:
        st.markdown("#### Service Performance & Latency")
        for name, val in [
            ("Speech Recognition", 0.35),
            ("Clinical Rules Engine", 0.22),
            ("Device Ingestion", 0.28),
            ("Visual AI Pipeline", 0.48),
            ("Audit Chain Write", 0.18),
        ]:
            st.caption(f"{name} (SLA < 400ms)")
            st.progress(val)
        banner("<strong>Backup & Restore Verification</strong><br/>Encrypted snapshots · Last restore drill: PASS", "info")

    st.markdown("#### Immutable Security Audit Trail Log")
    st.dataframe(AUDIT, use_container_width=True, hide_index=True)
    if st.button("← Back to Home"):
        go("home")
    st.caption("VINEXA Admin Console v1.2 · DPDP Act 2023 Compliant · 0 Errors · Refresh 10s")
