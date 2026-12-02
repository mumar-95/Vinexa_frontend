"""Interactive patient kiosk — Screens 01–09 (no document screenshots)."""

from __future__ import annotations

import base64
import html

import streamlit as st

from components import (
    banner,
    camera_frame_placeholder,
    emergency_note,
    go,
    header,
    mascot_panel,
    pill,
    rash_placeholder,
    show_session_photo,
    stepper,
)
from mock_data import (
    AI,
    APPROVED_TESTS,
    CYCLE,
    LANGUAGES,
    PATIENT,
    PATIENT_STEPS,
    SYMPTOMS,
    TRANSCRIPT,
    TRIAGE_CHECKS,
    VITALS,
    WELCOME_DOCTOR,
    WELCOME_DOCTOR_CLEAN,
    welcome_copy,
)


def _doctor_panel(speech_title: str, speech_body: str) -> None:
    """Doctor card with overlaid, language-aware speech bubble."""
    asset = WELCOME_DOCTOR_CLEAN if WELCOME_DOCTOR_CLEAN.exists() else WELCOME_DOCTOR
    if not asset.exists():
        st.info("Doctor welcome image not found.")
        return

    b64 = base64.b64encode(asset.read_bytes()).decode("ascii")
    title = html.escape(speech_title)
    body = html.escape(speech_body)
    st.markdown(
        f"""
<div class="vx-doctor-card">
  <img src="data:image/png;base64,{b64}" alt="VINEXA Health Assistant" />
  <div class="vx-speech-dyn">
    <strong>{title}</strong>
    <p>{body}</p>
  </div>
</div>
        """,
        unsafe_allow_html=True,
    )


def screen_welcome() -> None:
    """Welcome & Language Selection — matches Screen 01 design deck."""
    t = welcome_copy(st.session_state.get("language", "English"))

    # —— Header bar (brand + site | accessibility controls) ——
    brand_col, ctrl_col = st.columns([1.55, 1.45], gap="medium")
    with brand_col:
        st.markdown(
            f"""
<div class="vx-welcome-header">
  <div class="vx-brand">
    <div class="vx-logo">V</div>
    <div>
      <h1>VINEXA™</h1>
      <p>AI HEALTHCARE INTELLIGENCE | ANY TIME CLINIC • HEALTH ATM</p>
    </div>
  </div>
  <div class="vx-welcome-site">{html.escape(t["site_line"])}</div>
</div>
            """,
            unsafe_allow_html=True,
        )
    with ctrl_col:
        c1, c2, c3, c4 = st.columns([0.55, 0.55, 1.55, 1.35])
        with c1:
            if st.button("A", key="welcome_font_sm", use_container_width=True):
                st.session_state.font_scale = "small"
                st.rerun()
        with c2:
            if st.button("A+", key="welcome_font_lg", use_container_width=True):
                st.session_state.font_scale = "large"
                st.rerun()
        with c3:
            audio_on = st.session_state.audio_prompts
            if st.button(
                t["audio_on"] if audio_on else t["audio_off"],
                key="welcome_audio",
                use_container_width=True,
                type="primary" if audio_on else "secondary",
            ):
                st.session_state.audio_prompts = not audio_on
                st.rerun()
        with c4:
            if st.button(t["help"], key="welcome_help", use_container_width=True):
                st.info("Operator assistance requested.")

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)

    # —— Main: doctor card | get-started card ——
    left, right = st.columns([1, 1.05], gap="large")

    with left:
        _doctor_panel(t["speech_title"], t["speech_body"])

    with right:
        st.markdown(
            f"""
<div class="vx-welcome-panel">
  <p class="vx-eyebrow">{html.escape(t["get_started"])}</p>
  <h2>{html.escape(t["title"])}</h2>
  <p class="vx-sub">{html.escape(t["subtitle"])}</p>
  <p class="vx-features">{html.escape(t["features"])}</p>
  <p class="vx-lang-label">{html.escape(t["select_lang"])}</p>
</div>
            """,
            unsafe_allow_html=True,
        )

        lang_cols = st.columns(5)
        for i, (key, label) in enumerate(LANGUAGES):
            with lang_cols[i]:
                selected = st.session_state.language == key
                if st.button(
                    ("✓ " if selected else "") + label,
                    key=f"lang_{key}",
                    use_container_width=True,
                    type="primary" if selected else "secondary",
                ):
                    st.session_state.language = key
                    st.rerun()

        st.markdown("<div style='height:0.85rem'></div>", unsafe_allow_html=True)
        if st.button(t["start"], type="primary", use_container_width=True, key="welcome_start"):
            go("s02")
        st.markdown(
            f"<p class='vx-welcome-duration'>{html.escape(t['duration'])}</p>",
            unsafe_allow_html=True,
        )

    # —— Footer bar ——
    f1, f2, f3, f4 = st.columns([1.25, 1.7, 1.7, 1.15], gap="small")
    with f1:
        st.markdown(
            f"""
<div class="vx-welcome-foot-item">
  <span class="vx-foot-ico">🔒</span>
  <div><strong>{html.escape(t["privacy_title"])}</strong><br/>{html.escape(t["privacy"])}</div>
</div>
            """,
            unsafe_allow_html=True,
        )
    with f2:
        st.markdown(
            f"""
<div class="vx-welcome-foot-item">
  <span class="vx-foot-ico">🩺</span>
  <div>{html.escape(t["rmp"])}</div>
</div>
            """,
            unsafe_allow_html=True,
        )
    with f3:
        st.markdown(
            f"""
<div class="vx-welcome-foot-item warn">
  <span class="vx-foot-ico">⚠️</span>
  <div>{html.escape(t["emergency"])}</div>
</div>
            """,
            unsafe_allow_html=True,
        )
    with f4:
        if st.button("🚨 " + t["emergency_btn"], key="welcome_emergency", use_container_width=True):
            st.error("For medical emergencies, call 108 immediately.")


def screen_consent() -> None:
    header()
    stepper(PATIENT_STEPS, 1)
    banner("Please review our data protection practices and provide your consent to begin your health check.", "info")
    st.markdown(
        """
<div class="vx-card"><div class="vx-card-title">Privacy Notice & Patient Consent</div>
<div class="vx-banner info"><strong>Plain-Language Privacy Notice (DPDP Act 2023 Compliant)</strong>
<ul>
<li><strong>Data Minimization</strong> — only what is needed for this checkup</li>
<li><strong>Secure Storage & Confidentiality</strong> — encrypted session data</li>
<li><strong>RMP Review</strong> — Registered Medical Practitioner reviews findings</li>
<li><strong>Session Reset</strong> — kiosk data wiped after you finish</li>
<li><strong>Your Rights</strong> — decline and exit anytime</li>
</ul></div></div>""",
        unsafe_allow_html=True,
    )
    st.markdown("#### Explicit Consent & Authorizations")
    c1, c2 = st.columns(2)
    with c1:
        st.session_state.consent_data = st.checkbox(
            "Clinical Data Processing Consent (Required)", value=st.session_state.consent_data
        )
    with c2:
        st.session_state.consent_photo = st.checkbox(
            "Clinical Rash & Skin Photography Consent (Required)", value=st.session_state.consent_photo
        )
    banner("VINEXA is a care navigation and clinical decision support system — not a substitute for a doctor.", "warn")
    can = st.session_state.consent_data and st.session_state.consent_photo
    b1, b2 = st.columns(2)
    with b1:
        if st.button("Decline and Exit", use_container_width=True):
            go("home")
    with b2:
        if st.button("Agree and Continue →", type="primary", use_container_width=True, disabled=not can):
            go("s03")
    if not can:
        st.caption("Consent gate cannot be bypassed — both authorizations required.")


def screen_voice() -> None:
    header()
    stepper(PATIENT_STEPS, 2)
    left, right = st.columns([1.05, 0.95], gap="large")
    with left:
        st.markdown('<div class="vx-card"><div class="vx-card-title">Voice Symptom Intake</div>', unsafe_allow_html=True)
        st.caption("Speak clearly into the microphone. Tell us how you are feeling, where it hurts, and when it started.")
        if st.session_state.listening:
            st.markdown(pill("🎤 MICROPHONE ACTIVE • LISTENING...", "success"), unsafe_allow_html=True)
            st.markdown('<div class="vx-mic">🎙️</div>', unsafe_allow_html=True)
            st.caption("Live Audio Capture • Ambient Noise Filtered")
        else:
            st.markdown(pill("MICROPHONE STANDBY", "unknown"), unsafe_allow_html=True)
            st.markdown('<div class="vx-mic" style="opacity:.55;">🎙️</div>', unsafe_allow_html=True)

        r1, r2, r3 = st.columns(3)
        with r1:
            if st.button("▶ Start Listening", type="primary", use_container_width=True):
                st.session_state.listening = True
                st.session_state.transcript = TRANSCRIPT[:90] + "…"
                st.rerun()
        with r2:
            if st.button("⏹ Stop & Transcribe", use_container_width=True):
                st.session_state.listening = False
                st.session_state.transcript = TRANSCRIPT
                st.rerun()
        with r3:
            if st.button("Clear", use_container_width=True):
                st.session_state.listening = False
                st.session_state.transcript = ""
                st.session_state.transcript_confirmed = False
                st.rerun()

        st.markdown("**LIVE TRANSCRIPT (CONFIRM OR EDIT TEXT)**")
        st.session_state.transcript = st.text_area(
            "Transcript", value=st.session_state.transcript, height=130, label_visibility="collapsed"
        )
        e1, e2 = st.columns(2)
        with e1:
            st.button("Edit Text", use_container_width=True)
        with e2:
            if st.button("Confirm Transcript", type="primary", use_container_width=True):
                if st.session_state.transcript.strip():
                    st.session_state.transcript_confirmed = True
                    st.session_state.listening = False
                    st.success("Transcript confirmed.")
                else:
                    st.warning("Transcript is empty.")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown(
            '<div class="vx-card"><div class="vx-card-title">Extracted Symptom Summary</div>'
            '<p class="vx-muted">Tap a tag to cycle Confirmed → Unknown → Denied (no silent guessing).</p>',
            unsafe_allow_html=True,
        )
        for section, items in SYMPTOMS:
            st.markdown(f"**{section}**")
            cols = st.columns(2)
            for i, (name, _) in enumerate(items):
                kind = st.session_state.symptom_tags.get(name, "unknown")
                with cols[i % 2]:
                    if st.button(f"{name} [{kind.title()}]", key=f"sym_{name}", use_container_width=True):
                        st.session_state.symptom_tags[name] = CYCLE[kind]
                        st.rerun()
        extra = st.text_input("Add Missing Information +")
        if st.button("Add symptom") and extra.strip():
            st.session_state.symptom_tags[extra.strip()] = "confirmed"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    emergency_note()
    b1, b2, b3 = st.columns([1.2, 1.2, 1.8])
    with b1:
        if st.button("← Back to Consent", use_container_width=True):
            go("s02")
    with b2:
        if st.button("Cancel Session", use_container_width=True):
            go("home")
    with b3:
        if st.button(
            "PROCEED TO CAMERA ASSESSMENT →",
            type="primary",
            use_container_width=True,
            disabled=not bool(st.session_state.transcript.strip()),
        ):
            go("s04")


def screen_camera() -> None:
    header(extra=["Kiosk Camera 01 • ONLINE"])
    stepper(PATIENT_STEPS, 3)
    left, right = st.columns([1.15, 0.85], gap="large")
    with left:
        st.markdown("#### STEP 4: Rash Camera Capture & Preview")
        st.caption("Align the affected skin area inside the framing brackets and capture.")

        # Interactive framing UI (not a document image)
        if not st.session_state.captured_photo:
            camera_frame_placeholder()

        shot = st.camera_input("Capture rash photo with device camera")
        if shot is not None:
            st.session_state.captured_photo = shot.getvalue()
            st.session_state.photo_confirmed = False
            st.session_state.image_quality = "GOOD"

        if st.session_state.captured_photo:
            st.image(
                st.session_state.captured_photo,
                use_container_width=True,
                caption="YOUR CAPTURE — confirm to store for this session only",
            )

        q = st.session_state.image_quality
        st.markdown(
            pill(
                f"IMAGE QUALITY: {q} • Proper Lighting • In Focus • Close-up View",
                "success" if q == "GOOD" else "warn",
            ),
            unsafe_allow_html=True,
        )
        a1, a2, a3 = st.columns(3)
        with a1:
            if st.button("RETAKE PHOTO", use_container_width=True):
                st.session_state.captured_photo = None
                st.session_state.photo_confirmed = False
                st.rerun()
        with a2:
            if st.button("Mark Quality Poor", use_container_width=True):
                st.session_state.image_quality = "POOR"
                st.rerun()
        with a3:
            if st.button("CONFIRM PHOTO & CONTINUE", type="primary", use_container_width=True):
                if not st.session_state.captured_photo:
                    st.warning("Capture a photo first using the camera.")
                elif st.session_state.image_quality == "POOR":
                    go("s09")
                else:
                    st.session_state.photo_confirmed = True
                    go("s05")
        if st.button("Open fallback protocol →"):
            go("s09")
    with right:
        st.markdown(
            """
<div class="vx-card"><div class="vx-card-title">Camera Capture Guide</div>
<ol><li>Place forearm under the camera.</li><li>Hold steady for focus and exposure.</li><li>Keep the rash centered.</li></ol></div>
<div class="vx-card"><div class="vx-banner info"><strong>🔒 Strict Patient Privacy</strong><br/>
No image stored before confirmation. Wiped at session end.</div></div>
<div class="vx-card"><div class="vx-card-title">Expected Next Steps</div>
<p class="vx-muted">After confirm, safety triage unlocks permitted POC tests.</p></div>""",
            unsafe_allow_html=True,
        )
    emergency_note()
    if st.button("← Back"):
        go("s03")


def screen_triage() -> None:
    header()
    stepper(PATIENT_STEPS, 4)
    banner(
        "<strong>DETERMINISTIC SAFETY TRIAGE: PASSED • NO EMERGENCY RED FLAGS DETECTED</strong><br/>"
        "Clinician-approved protocols evaluated. Cleared for routine screening. "
        + pill("CLINICALLY VALIDATED PROTOCOL v1.2", "success"),
        "success",
    )
    left, right = st.columns([0.95, 1.05], gap="large")
    with left:
        st.markdown(
            f"""<div class="vx-card"><div class="vx-card-title">Patient Clinical Profile & Pathway</div>
<p><strong>{PATIENT['name']}</strong> · {PATIENT['sex']}, {PATIENT['age']}<br/>{PATIENT['complaint']}</p></div>""",
            unsafe_allow_html=True,
        )
        for name, status in TRIAGE_CHECKS:
            st.markdown(f"✓ {name} — {pill(status, 'success')}", unsafe_allow_html=True)
        st.caption("Pathway Approved: Non-Urgent Diagnostic Routine Screening")
    with right:
        st.markdown(
            '<div class="vx-card"><div class="vx-card-title">Approved Screening Tests (Connected ATC Instruments)</div>',
            unsafe_allow_html=True,
        )
        st.caption("Only permitted, calibrated tests are shown.")
        for t in APPROVED_TESTS:
            st.checkbox(t, value=True, key=f"test_{t}")
            st.markdown(pill("READY", "ready"), unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    b1, b2, b3 = st.columns(3)
    with b1:
        if st.button("← Back to Camera", use_container_width=True):
            go("s04")
    with b2:
        if st.button("Cancel Session", use_container_width=True):
            go("home")
    with b3:
        if st.button("START GUIDED TESTS →", type="primary", use_container_width=True):
            go("s06")


def screen_vitals() -> None:
    header()
    stepper(PATIENT_STEPS, 5)
    step = st.session_state.vitals_step
    left, right = st.columns([0.9, 1.1], gap="large")
    with left:
        st.markdown('<div class="vx-card"><div class="vx-card-title">Guided Device Instructions</div>', unsafe_allow_html=True)
        st.markdown(
            pill("TEST EXECUTION IN PROGRESS" if step < 3 else "READINGS COMPLETE", "info" if step < 3 else "success"),
            unsafe_allow_html=True,
        )
        steps = ["Blood Pressure (NIBP)", "Oxygen Saturation (SpO2)", "Body Temperature"]
        for i, name in enumerate(steps):
            if i < step:
                st.markdown(f"✓ {i+1}. {name} — Reading Complete")
            elif i == step:
                st.markdown(f"▶ {i+1}. {name} — Capturing…")
                st.progress(0.55)
            else:
                st.markdown(f"○ {i+1}. {name} — Waiting")
        st.caption("Rest arm naturally • Breathe normally • Do not speak during cuff inflate")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Run / Next Reading", type="primary", use_container_width=True):
                if step < 3:
                    st.session_state.vitals_step = step + 1
                    st.rerun()
        with c2:
            if st.button("Reset Readings", use_container_width=True):
                st.session_state.vitals_step = 0
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        st.markdown("#### Device Readings & Automated Clinical Validation")
        m1, m2, m3 = st.columns(3)
        data = [
            (m1, "BLOOD PRESSURE", VITALS["bp"], f"Pulse {VITALS['pulse']}", step >= 1),
            (m2, "SpO2", VITALS["spo2"], f"PI {VITALS['pi']}", step >= 2),
            (m3, "TEMPERATURE", VITALS["temp_f"], VITALS["temp_c"], step >= 3),
        ]
        for col, title, val, sub, ready in data:
            with col:
                badge = pill("VALIDATED", "success") if ready else pill("PENDING", "warn")
                st.markdown(
                    f'<div class="vx-card"><div class="vx-muted">{title}</div>'
                    f'<div class="vx-metric">{val if ready else "— —"}</div><div>{sub} {badge}</div></div>',
                    unsafe_allow_html=True,
                )
        if step >= 3:
            banner("ALL PRIORITY VITALS VALIDATED SUCCESSFULLY", "success")
        else:
            banner("Complete all device readings to unlock summary.", "info")

    b1, b2, b3, b4 = st.columns([1.2, 1.2, 1.4, 1.8])
    with b1:
        if st.button("← Back", use_container_width=True):
            go("s05")
    with b2:
        if st.button("Cancel Session", use_container_width=True):
            go("home")
    with b3:
        if st.button("Repeat Test", use_container_width=True):
            st.session_state.vitals_step = 0
            st.rerun()
    with b4:
        if st.button(
            "VALIDATE & PROCEED TO SUMMARY →",
            type="primary",
            use_container_width=True,
            disabled=step < 3,
        ):
            go("s07")


def screen_summary() -> None:
    header()
    stepper(PATIENT_STEPS, 6)
    st.markdown("#### Patient Health Summary Report & Next Steps")
    r1, r2 = st.columns(2, gap="medium")
    with r1:
        st.markdown(
            f"""<div class="vx-card"><div class="vx-section-bar">1. Patient-Reported Facts</div>
<p><strong>{PATIENT['name']}</strong> · Age {PATIENT['age']} · {PATIENT['sex']}</p>
<p><strong>Chief Complaint:</strong> {PATIENT['chief_complaint']}</p>
<p><strong>History:</strong> {PATIENT['history']}</p>
<p>{pill("CONFIRMED BY PATIENT", "success")}</p></div>""",
            unsafe_allow_html=True,
        )
        if st.session_state.transcript:
            with st.expander("View transcript"):
                st.write(st.session_state.transcript)
    with r2:
        st.markdown(
            f"""<div class="vx-card"><div class="vx-section-bar">2. Measured Device Findings</div>
<div class="vx-banner info">DIRECT INSTRUMENT READINGS • VERIFIED HARDWARE CAPTURE</div>
<p>BP {VITALS['bp']} · Pulse {VITALS['pulse']}<br/>SpO2 {VITALS['spo2']} · Temp {VITALS['temp_f']}</p></div>""",
            unsafe_allow_html=True,
        )
    r3, r4 = st.columns(2, gap="medium")
    with r3:
        st.markdown(
            f"""<div class="vx-card"><div class="vx-section-bar">3. AI Interpretation (Not a Diagnosis)</div>
<div class="vx-banner warn">AI-GUIDED CARE NAVIGATION • NOT A CLINICAL DIAGNOSIS • REQUIRES RMP REVIEW</div>
<p><strong>{AI['category']}</strong> ({AI['confidence']}% confidence)</p></div>""",
            unsafe_allow_html=True,
        )
        show_session_photo(caption="Captured Photo: Forearm")
    with r4:
        st.markdown(
            """<div class="vx-card"><div class="vx-section-bar">4. Recommended Next Steps & RMP Review</div>
<ol>
<li><strong>RMP Review:</strong> Dr. Vinod Kumar Pentakota, RMP</li>
<li><strong>Specialist Follow-up:</strong> Dermatology if worsening</li>
<li><strong>General Care:</strong> Avoid scratching; wash gently</li>
<li><strong>Emergency:</strong> Swelling/breathlessness → call 108</li>
</ol></div>""",
            unsafe_allow_html=True,
        )
    a1, a2, a3, a4 = st.columns(4)
    with a1:
        if st.button("PRINT HEALTH REPORT", use_container_width=True):
            st.success("Print job sent.")
    with a2:
        if st.button("GET QR CODE ON PHONE", use_container_width=True):
            st.code("VINEXA-QR-ATC-2026-1104")
            st.success("Scan QR to Download PDF")
    with a3:
        if st.button("FINISH & RESET KIOSK →", type="primary", use_container_width=True):
            go("s08")
    with a4:
        if st.button("← Back to Vitals", use_container_width=True):
            go("s06")


def screen_thanks() -> None:
    header(dark=False, extra=["SESSION COMPLETED"])
    stepper(PATIENT_STEPS, 7)
    c1, c2, c3 = st.columns([1, 1.2, 1])
    with c2:
        mascot_panel()
    st.markdown(
        """<div style="text-align:center;"><h2 style="color:#002D5B;">Thank You for Visiting VINEXA Health ATM — Visit Again!</h2>
<p class="vx-muted">Your health check session is complete. Smarter care for a healthier tomorrow.</p></div>""",
        unsafe_allow_html=True,
    )
    banner(
        "<strong>🔒 Session Ended & Personal Data Cleared for Next Patient</strong><br/>"
        "Temporary transcripts, camera images, and vitals caches permanently wiped from this kiosk.",
        "info",
    )
    for key in (
        "transcript",
        "captured_photo",
        "photo_confirmed",
        "transcript_confirmed",
        "listening",
        "consent_data",
        "consent_photo",
    ):
        st.session_state[key] = (
            False if key not in ("transcript", "captured_photo") else ("" if key == "transcript" else None)
        )
    st.session_state.vitals_step = 0

    cards = st.columns(3)
    for col, title, body in [
        (cards[0], "📄 Report Sent", "Sent to registered mobile number"),
        (cards[1], "❤️ Vitals Saved", "BP, SpO2, Temp recorded"),
        (cards[2], "👨‍⚕️ RMP Notified", "Awaiting clinical review"),
    ]:
        with col:
            st.markdown(
                f'<div class="vx-card" style="text-align:center;"><h4>{title}</h4><p class="vx-muted">{body}</p></div>',
                unsafe_allow_html=True,
            )
    b1, b2, b3 = st.columns([1, 1.4, 1])
    with b2:
        if st.button("🏠 RETURN TO HOME", type="primary", use_container_width=True):
            go("home")
        st.caption("Kiosk will reset automatically in 15 seconds (simulated).")
    with b3:
        if st.button("Print Receipt / Summary", use_container_width=True):
            st.success("Receipt printed.")


def screen_fallback() -> None:
    header(subtitle="UNUSABLE IMAGE & DEVICE FALLBACK PROTOCOL")
    stepper(PATIENT_STEPS, 3)
    banner("<strong>FALLBACK PROTOCOL ACTIVE.</strong> " + pill("FALLBACK MODE v1.2", "warn"), "warn")
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown(
            '<div class="vx-card"><div class="vx-section-bar">Rash Photo Quality Insufficient</div></div>',
            unsafe_allow_html=True,
        )
        if st.session_state.captured_photo:
            st.image(st.session_state.captured_photo, use_container_width=True, caption="Unusable capture")
        else:
            rash_placeholder(unusable=True, caption="No invented condition category assigned")
        st.markdown(
            '<div class="vx-banner warn">✗ Excessive Motion Blur<br/>✗ Insufficient Lighting<br/>✗ Poor Contrast</div>',
            unsafe_allow_html=True,
        )
        x1, x2 = st.columns(2)
        with x1:
            if st.button("RETAKE PHOTO", type="primary", use_container_width=True):
                st.session_state.image_quality = "GOOD"
                st.session_state.captured_photo = None
                go("s04")
        with x2:
            if st.button("CONTINUE WITHOUT PHOTO CATEGORY", use_container_width=True):
                st.session_state.continue_without_photo = True
                go("s05")
    with right:
        st.markdown(
            """<div class="vx-card"><div class="vx-section-bar">Point-of-Care Analyzer Offline</div>
<div class="vx-banner warn">CONNECTION STATUS: OFFLINE (Device: ATC-POC-401)</div></div>""",
            unsafe_allow_html=True,
        )
        st.session_state.manual_rbs = st.number_input(
            "Random Blood Sugar (RBS) — MANUAL",
            min_value=0.0,
            max_value=600.0,
            value=float(st.session_state.manual_rbs or 0),
        )
        st.session_state.manual_hb = st.number_input(
            "Hemoglobin (Hb) — MANUAL",
            min_value=0.0,
            max_value=25.0,
            value=float(st.session_state.manual_hb or 0),
        )
        if st.button("Enter Manual Results", use_container_width=True):
            st.success("Manual values explicitly labelled for RMP review.")
        st.session_state.defer_blood = st.checkbox(
            "DEFER BLOOD TESTS & PROCEED WITH VITALS (Recommended for self-service)",
            value=st.session_state.defer_blood,
        )
    emergency_note()
    b1, b2 = st.columns(2)
    with b1:
        if st.button("Cancel Session", use_container_width=True):
            go("home")
    with b2:
        if st.button("PROCEED TO CONNECTED VITALS →", type="primary", use_container_width=True):
            go("s05")
