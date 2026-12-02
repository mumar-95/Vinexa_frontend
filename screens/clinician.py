"""Interactive clinician portal — Screens 10, 12–16 (no document screenshots)."""

from __future__ import annotations

import streamlit as st

from components import banner, go, header, login_brand_panel, pill, show_session_photo, stepper
from mock_data import AI, DOCTOR, LABS, PATIENT, QUEUE, RMP_STEPS, RX, SESSION, VITALS


def _nav(active: str) -> None:
    tabs = [
        ("Review Queue", "s13"),
        ("Case Workspace", "s10"),
        ("Source History", "s14"),
        ("Visual Adjudication", "s15"),
        ("Sign-Off", "s16"),
    ]
    cols = st.columns(len(tabs))
    for i, (label, target) in enumerate(tabs):
        with cols[i]:
            if st.button(
                label,
                key=f"cnav_{active}_{target}",
                use_container_width=True,
                type="primary" if active == target else "secondary",
            ):
                go(target)


def _urgency(u: str) -> str:
    return pill(
        u,
        {"URGENT": "urgent", "CRITICAL": "urgent", "HIGH": "warn", "ROUTINE": "info", "REFERRED": "confirmed"}.get(
            u, "info"
        ),
    )


def screen_login() -> None:
    left, right = st.columns([1, 1.05], gap="large")
    with left:
        login_brand_panel()
    with right:
        st.markdown(
            pill("System Status: Online • Nodes Functional", "success")
            + ' <span class="vx-muted">Version 1.2.4</span>',
            unsafe_allow_html=True,
        )
        st.markdown("### Registered Medical Practitioner (RMP) Login")
        st.caption("Secure authentication for authorized medical officers & RMPs")
        if st.button("🔑 Log in with Hospital OIDC Single Sign-On (SSO)", use_container_width=True):
            go("s13")
        st.caption("OR CONTINUE WITH MEDICAL COUNCIL CREDENTIALS")
        reg = st.text_input("Medical Council Registration Number (MCI / State Council)", value=DOCTOR["reg"])
        email = st.text_input("Official Email / RMP Username", value=DOCTOR["email"])
        password = st.text_input("Password", type="password", value="demo")
        banner("2FA SECURED: A 6-digit OTP will be sent to your NMC-registered mobile & email (simulated).", "info")
        st.checkbox("Keep me logged in on this clinical workstation", value=True)
        if st.button("AUTHENTICATE & ACCESS PORTAL →", type="primary", use_container_width=True):
            if reg.strip() and email.strip() and password.strip():
                go("s13")
            else:
                st.error("Enter credentials.")
        banner("SECURITY NOTICE: Unauthorized access prohibited under IT Act 2000 and DPDP Act 2023.", "warn")
        if st.button("← Back to Home"):
            go("home")


def screen_queue() -> None:
    header(
        subtitle="CLINICIAN PORTAL | AI HEALTHCARE INTELLIGENCE",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"], DOCTOR["role"]],
    )
    stepper(RMP_STEPS, 1)
    _nav("s13")
    banner("<strong>3 PRIORITY ESCALATIONS</strong> • 18 cases total awaiting triage (demo subset)", "warn")
    fcols = st.columns(4)
    for i, f in enumerate(["All", "Urgent", "Pending", "Referred"]):
        with fcols[i]:
            if st.button(
                f,
                key=f"qf_{f}",
                use_container_width=True,
                type="primary" if st.session_state.queue_filter == f else "secondary",
            ):
                st.session_state.queue_filter = f
                st.rerun()
    filt = st.session_state.queue_filter
    cases = QUEUE
    if filt == "Urgent":
        cases = [c for c in cases if c["urgency"] in ("URGENT", "CRITICAL", "HIGH")]
    elif filt == "Referred":
        cases = [c for c in cases if c["urgency"] == "REFERRED"]
    for case in cases:
        c1, c2, c3 = st.columns([2, 1.5, 1.2])
        with c1:
            st.markdown(f"**#{case['id']}** · {case['name']} · {case['demo']}")
            st.caption(case["complaint"])
        with c2:
            st.markdown(_urgency(case["urgency"]) + f" · {case['wait']}", unsafe_allow_html=True)
        with c3:
            label = "OPEN EMERGENCY REVIEW" if case["urgency"] == "CRITICAL" else "OPEN CASE REVIEW"
            if st.button(label, key=f"open_{case['id']}", type="primary", use_container_width=True):
                go("s10" if case["id"] == SESSION["id"] else "s14")


def screen_workspace() -> None:
    header(
        subtitle="CLINICIAN PORTAL | AI HEALTHCARE INTELLIGENCE",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"]],
    )
    _nav("s10")
    st.markdown(f"### CASE REVIEW: PATIENT #{SESSION['id']}")
    st.caption(
        f"{PATIENT['name']} | Age {PATIENT['age']} | {PATIENT['sex']} | Language: Telugu & English | Kiosk: Oxygen Homes, Hyd"
    )
    left, mid, right = st.columns([1, 1.4, 1], gap="medium")
    with left:
        st.markdown("#### Review Queue")
        for case in QUEUE[:4]:
            active = case["id"] == SESSION["id"]
            st.markdown(
                f"<div class='vx-card' style='{'border:2px solid #00A8B5;' if active else ''}'>"
                f"<strong>#{case['id']}</strong><br/>{case['name']} · {case['demo']}<br/>{_urgency(case['urgency'])}</div>",
                unsafe_allow_html=True,
            )
    with mid:
        st.write(PATIENT["chief_complaint"])
        st.markdown(
            f"**Vitals:** BP {VITALS['bp']} · Pulse {VITALS['pulse']} · SpO2 {VITALS['spo2']} · Temp {VITALS['temp_f']}"
        )
        i1, i2 = st.columns(2)
        with i1:
            st.markdown("**Original Kiosk Camera Photo**")
            show_session_photo(caption="Session capture (from kiosk camera)")
        with i2:
            st.markdown("**AI Visual Assessment**")
            st.write(AI["category"])
            st.progress(AI["confidence"] / 100)
            banner("AI INTERPRETATION — NOT A DIAGNOSIS", "warn")
        options = ["Confirm Assessment", "Adjust Diagnosis", "Request Specialist Review"]
        st.session_state.clinician_decision = st.radio(
            "Decision",
            options,
            horizontal=True,
            index=options.index(st.session_state.clinician_decision)
            if st.session_state.clinician_decision in options
            else 0,
        )
        if st.session_state.clinician_decision == "Adjust Diagnosis":
            st.session_state.override_category = st.text_input(
                "Corrected category", value=st.session_state.override_category or AI["category"]
            )
        st.session_state.rmp_notes = st.text_area(
            "Clinical Notes & Prescription", value=st.session_state.rmp_notes, height=110
        )
        b1, b2, b3 = st.columns(3)
        with b1:
            if st.button("Escalate to Teleconsultation", use_container_width=True):
                st.warning("Teleconsultation notified.")
        with b2:
            if st.button("Refer to Specialist", use_container_width=True):
                go("s16")
        with b3:
            if st.button("Approve, Sign & Issue Report", type="primary", use_container_width=True):
                st.session_state.signed = True
                go("s16")
    with right:
        st.markdown(
            f"#### Point-of-Care Blood Panel {pill('ATC POC VERIFIED', 'success')}",
            unsafe_allow_html=True,
        )
        for lab in LABS:
            st.markdown(
                f"<div class='vx-card'><strong>{lab['name']}</strong><br/>"
                f"<span class='vx-metric' style='font-size:1.2rem;'>{lab['value']}</span><br/>"
                f"{pill(lab['status'], 'success')} <span class='vx-muted'>{lab['ref']}</span></div>",
                unsafe_allow_html=True,
            )


def screen_provenance() -> None:
    header(
        subtitle="CLINICIAN PORTAL | AI HEALTHCARE INTELLIGENCE",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"]],
    )
    stepper(RMP_STEPS, 2)
    _nav("s14")
    st.markdown(
        f"**{PATIENT['name']}** · {PATIENT['age']}{PATIENT['sex'][0]} · Session {SESSION['id']} · "
        f"{pill('SAFETY TRIAGE PASSED', 'success')}",
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        st.markdown(
            '<div class="vx-card"><div class="vx-card-title">Source Transcript & Audio</div>'
            '<p>🎙️ AUD-ATC-1104</p><p class="vx-muted">0:42 / 1:18</p></div>',
            unsafe_allow_html=True,
        )
        for ts, text in [
            ("00:02–00:15", "Mild fever and burning dry cough since yesterday morning."),
            ("00:16–00:38", "Body aches, no breathing difficulty. Itchy red rash on right forearm."),
            ("00:39–00:58", "Paracetamol 650mg once. No known drug allergies."),
        ]:
            st.markdown(
                f"<div class='vx-banner info'><small>[{ts}]</small><br/>{text}</div>",
                unsafe_allow_html=True,
            )
        st.caption("STT Confidence: 98.4%")
    with c2:
        st.markdown("#### Structured Symptom History")
        for name, label, kind in [
            ("Dry Cough", "CONFIRMED", "confirmed"),
            ("Mild Fever", "CONFIRMED", "confirmed"),
            ("Forearm Rash", "CONFIRMED", "confirmed"),
            ("Dyspnea", "DENIED", "denied"),
            ("Chest Pain", "DENIED", "denied"),
            ("Drug Allergies", "DENIED", "denied"),
        ]:
            st.markdown(f"{name} → {pill(label, kind)}", unsafe_allow_html=True)
    with c3:
        st.markdown("#### Validated Lab Findings")
        for lab in LABS:
            st.markdown(
                f"<div class='vx-card'><strong>{lab['name']}</strong><br/>{lab['value']} "
                f"{pill(lab['status'], 'success')}</div>",
                unsafe_allow_html=True,
            )
        st.markdown(
            f"<div class='vx-card'><strong>BP / SpO2</strong><br/>{VITALS['bp']} · {VITALS['spo2']} "
            f"{pill('NORMAL', 'success')}</div>",
            unsafe_allow_html=True,
        )
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("View Original Camera Assessment", use_container_width=True):
            go("s15")
    with b2:
        st.button("Edit Notes / Annotations", use_container_width=True)
    with b3:
        if st.button("PROCEED TO CLINICAL REVIEW & SIGN →", type="primary", use_container_width=True):
            go("s15")


def screen_adjudication() -> None:
    header(
        subtitle="CLINICIAN PORTAL | AI HEALTHCARE INTELLIGENCE",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"]],
    )
    stepper(RMP_STEPS, 3)
    _nav("s15")
    st.markdown(f"### Visual Rash Adjudication — #{SESSION['id']}")
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(
            '<div class="vx-card"><div class="vx-section-bar">1. Original Kiosk Camera Rash Photo</div></div>',
            unsafe_allow_html=True,
        )
        show_session_photo(caption="Kiosk session capture")
        # Allow clinician to attach/review another photo interactively
        extra = st.file_uploader("Upload / replace clinical photo for review", type=["png", "jpg", "jpeg"])
        if extra is not None:
            st.session_state.captured_photo = extra.getvalue()
            st.rerun()
        st.slider("Zoom", 100, 200, 100)
        t1, t2, t3 = st.columns(3)
        t1.button("Reset View")
        t2.button("Rotate 90°")
        t3.button("Enhance Contrast")
    with right:
        st.markdown(
            '<div class="vx-card"><div class="vx-section-bar" style="background:#008C98;">'
            "2. AI Visual Assessment & Clinician Adjudication</div></div>",
            unsafe_allow_html=True,
        )
        banner("VINEXA AI VISUAL ASSESSMENT ENGINE (v2.4) — reference only, not a diagnosis.", "info")
        st.markdown(" ".join(pill(f"✓ {f}", "success") for f in AI["features"]), unsafe_allow_html=True)
        st.markdown(f"**Predicted Category:** {AI['category']}")
        st.progress(AI["confidence"] / 100)
        st.caption(f"{AI['confidence']}% Probable (Uncertainty: {100 - AI['confidence']}%)")
        d1, d2, d3 = st.columns(3)
        with d1:
            if st.button("Agree with Category", type="primary", use_container_width=True):
                st.session_state.adjudication = "agree"
                st.success("Agreed.")
        with d2:
            if st.button("Correct / Override", use_container_width=True):
                st.session_state.adjudication = "override"
                st.rerun()
        with d3:
            if st.button("Mark Image Unusable", use_container_width=True):
                st.session_state.adjudication = "unusable"
                st.warning("Unusable — no invented category.")
        st.info(f"Adjudication: **{st.session_state.adjudication}**")
        if st.session_state.adjudication == "override":
            st.session_state.override_category = st.text_input(
                "Override category", value=st.session_state.override_category
            )
        st.session_state.rmp_notes = st.text_area(
            "RMP Clinical Notes & Adjudication Rationale", value=st.session_state.rmp_notes, height=110
        )
        st.session_state.referral = st.selectbox(
            "Referral Recommendation",
            [
                "Dermatology Follow-up (Routine)",
                "Dermatology Follow-up (Urgent)",
                "No Referral",
                "Emergency Escalation",
            ],
        )
        b1, b2 = st.columns(2)
        with b1:
            if st.button("Cancel / Defer", use_container_width=True):
                go("s13")
        with b2:
            if st.button("APPROVE & SIGN ADJUDICATION →", type="primary", use_container_width=True):
                go("s16")


def screen_signoff() -> None:
    header(
        subtitle="CLINICIAN PORTAL | AI HEALTHCARE INTELLIGENCE",
        dark=True,
        show_session=False,
        extra=[DOCTOR["name"]],
    )
    stepper(RMP_STEPS, 4)
    _nav("s16")
    banner(
        "<strong>CLINICAL ACCOUNTABILITY SEPARATION:</strong> RMP decision space. AI suggestions are reference-only. "
        + pill(f"RMP AUTHENTICATED · {DOCTOR['reg']}", "success"),
        "info",
    )
    left, mid, right = st.columns([1, 1.3, 1], gap="medium")
    with left:
        st.markdown(
            f"""<div class="vx-card"><div class="vx-card-title">Patient Case & AI Reference</div>
<p><strong>{PATIENT['name']}</strong> · {PATIENT['age']}{PATIENT['sex'][0]} · #{SESSION['id']}</p>
<p>{PATIENT['complaint']}</p>
<p>BP {VITALS['bp']} · SpO2 {VITALS['spo2']} · HR {VITALS['pulse']} · Temp {VITALS['temp_f']}</p></div>""",
            unsafe_allow_html=True,
        )
        show_session_photo(caption="AI reference photo (session)")
        banner(f"AI: {AI['category']} ({AI['confidence']}%) — AI REFERENCE ONLY", "warn")
    with mid:
        st.markdown("#### A) Clinician Clinical Notes")
        st.session_state.rmp_notes = st.text_area(
            "Notes", value=st.session_state.rmp_notes, height=130, label_visibility="collapsed"
        )
        st.markdown("#### B) E-Prescription (Rx)")
        st.dataframe(RX, use_container_width=True, hide_index=True)
        st.button("+ Add Medication / Drug Search")
    with right:
        st.markdown("#### C) Specialist Referral")
        st.checkbox("Dermatology", value=True)
        st.checkbox("Internal Medicine", value=False)
        st.checkbox("Emergency / Tele-RMP", value=False)
        st.text_area("Referral Notes", value="Routine dermatology review if not improving in 5–7 days.")
        st.session_state.disposition = st.selectbox(
            "D) Case Disposition",
            ["Completed & Referred to Specialist", "Completed — No Referral", "Escalate Emergency", "Save Draft"],
        )
        st.markdown(
            f"<div class='vx-card'><strong>E) Digital Sign-Off</strong><br/>Dr. P. Vinod Kumar, MD "
            f"{pill('Digitally Signed' if st.session_state.signed else 'Pending', 'success' if st.session_state.signed else 'warn')}</div>",
            unsafe_allow_html=True,
        )
        if st.button("SIGN & ISSUE FINAL REPORT →", type="primary", use_container_width=True):
            st.session_state.signed = True
            st.success("Final report signed & issued.")
            st.balloons()
        if st.button("Save Draft & Return to Queue", use_container_width=True):
            go("s13")
    st.caption("Audit Ref: AUD-78411-ATC · Data Protection: DPDP Act 2023 Compliant")
