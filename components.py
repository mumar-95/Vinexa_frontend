"""Shared interactive UI helpers."""

from __future__ import annotations

import streamlit as st

from mock_data import SESSION, SYMPTOMS


def go(screen: str) -> None:
    st.session_state.screen = screen
    st.rerun()


def init_state() -> None:
    tags = {name: kind for _sec, items in SYMPTOMS for name, kind in items}
    defaults = {
        "screen": "home",
        "language": "English",
        "audio_prompts": True,
        "font_scale": "normal",
        "consent_data": False,
        "consent_photo": False,
        "listening": False,
        "transcript": "",
        "transcript_confirmed": False,
        "symptom_tags": tags,
        "captured_photo": None,
        "photo_confirmed": False,
        "image_quality": "GOOD",
        "vitals_step": 0,
        "manual_rbs": 0.0,
        "manual_hb": 0.0,
        "defer_blood": False,
        "continue_without_photo": False,
        "rmp_notes": (
            "Localized pruritic erythematous maculopapular rash consistent with acute contact dermatitis. "
            "Advise topical Hydrocortisone 1% BID × 7 days, Cetirizine 10 mg HS × 5 days."
        ),
        "adjudication": "agree",
        "override_category": "",
        "referral": "Dermatology Follow-up (Routine)",
        "disposition": "Completed & Referred to Specialist",
        "queue_filter": "All",
        "clinician_decision": "Confirm Assessment",
        "signed": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def header(
    subtitle: str = "AI HEALTHCARE INTELLIGENCE | ANY TIME CLINIC • HEALTH ATM",
    *,
    dark: bool = True,
    extra: list[str] | None = None,
    show_session: bool = True,
) -> None:
    chips = []
    if show_session:
        chips += [
            f"Session: {SESSION['id']}",
            f"Site: {SESSION['site']}",
            f"Lang: {st.session_state.get('language', 'English')}",
        ]
    if extra:
        chips += extra
    chip_html = "".join(f'<span class="vx-chip">{c}</span>' for c in chips)
    cls = "vx-header" if dark else "vx-header light"
    st.markdown(
        f"""
<div class="{cls}">
  <div class="vx-brand"><div class="vx-logo">V</div>
  <div><h1>VINEXA™</h1><p>{subtitle}</p></div></div>
  <div class="vx-meta">{chip_html}</div>
</div>""",
        unsafe_allow_html=True,
    )


def stepper(steps: list[str], current: int) -> None:
    parts = []
    for i, label in enumerate(steps):
        state = "done" if i < current else ("active" if i == current else "")
        mark = "✓" if i < current else str(i + 1)
        parts.append(
            f'<div class="vx-step {state}"><div class="vx-step-dot">{mark}</div>'
            f'<div class="vx-step-label">{label}</div></div>'
        )
    st.markdown(f'<div class="vx-stepper">{"".join(parts)}</div>', unsafe_allow_html=True)


def pill(text: str, kind: str = "info") -> str:
    return f'<span class="vx-pill {kind}">{text}</span>'


def banner(text: str, kind: str = "info") -> None:
    st.markdown(f'<div class="vx-banner {kind}">{text}</div>', unsafe_allow_html=True)


def avatar_panel() -> None:
    """Interactive welcome avatar — built in UI, not a document screenshot."""
    st.markdown(
        """
<div class="vx-hero-avatar">
  <div class="vx-hero-emoji">👨‍⚕️</div>
  <div class="vx-speech">
    <strong>Welcome to Your AI Health Assistant!</strong><br/>
    Let’s begin your guided checkup today.
  </div>
</div>
        """,
        unsafe_allow_html=True,
    )


def camera_frame_placeholder() -> None:
    """Interactive framing guide until a live photo is captured."""
    st.markdown(
        """
<div class="vx-frame-box">
  <span class="vx-pill info">LIVE PREVIEW READY</span>
  <div class="vx-brackets" style="margin-top:1rem;">
    POSITION SKIN RASH<br/>WITHIN BRACKETS<br/><br/>Use the camera below to capture
  </div>
</div>
        """,
        unsafe_allow_html=True,
    )


def mascot_panel() -> None:
    st.markdown(
        """
<div class="vx-mascot">
  <div class="vx-mascot-emoji">🤖🩺</div>
  <p style="color:#002D5B;font-weight:600;margin:.5rem 0 0;">VINEXA Health ATM</p>
  <p class="vx-muted">Session complete — visit again!</p>
</div>
        """,
        unsafe_allow_html=True,
    )


def login_brand_panel() -> None:
    st.markdown(
        """
<div class="vx-login-panel">
  <div class="vx-brand" style="margin-bottom:1.5rem;">
    <div class="vx-logo">V</div>
    <div><h1 style="color:#fff;margin:0;">VINEXA™</h1>
    <p style="opacity:.85;">CLINICIAN PORTAL • AI HEALTHCARE INTELLIGENCE</p></div>
  </div>
  <h2 style="margin-top:.5rem;">Smarter Care Navigation, Verified Clinical Oversight.</h2>
  <p style="opacity:.9;">Connecting automated point-of-care diagnostics with Registered Medical
  Practitioners (RMP) for validated, evidence-grounded healthcare.</p>
  <div style="background:rgba(255,255,255,.08);border-radius:12px;padding:1rem;margin-top:1.5rem;">
    <strong>🔒 CLINICIAN SECURITY & COMPLIANCE</strong>
    <ul>
      <li>DPDP Act 2023 & Indian Telemedicine Guidelines Compliant</li>
      <li>End-to-End Encrypted Patient Case Transfer</li>
      <li>Cryptographically Signed RMP Case Verifications</li>
      <li>Multi-Factor Authentication (MFA) & National Council Verification</li>
    </ul>
  </div>
  <p style="font-size:.75rem;opacity:.7;margin-top:2rem;">Active Nodes: Hyderabad Network (Oxygen Homes • ATC-HYD-01)</p>
</div>
        """,
        unsafe_allow_html=True,
    )


def rash_placeholder(*, unusable: bool = False, caption: str = "Rash photo") -> None:
    """UI placeholder for rash when no live capture exists yet."""
    if unusable:
        st.markdown(
            f"""
<div class="vx-rash-card" style="background:#FFF7ED;border-color:#FDBA74;">
  <div class="big">📷⚠️</div>
  <p><strong>Photo quality insufficient</strong></p>
  <p class="vx-muted">{caption}</p>
</div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
<div class="vx-rash-card">
  <div class="big">🩹</div>
  <p><strong>{caption}</strong></p>
  <p class="vx-muted">Capture from kiosk camera during patient session</p>
</div>
            """,
            unsafe_allow_html=True,
        )


def show_session_photo(*, caption: str = "Captured Photo", fallback_unusable: bool = False) -> None:
    """Show live session capture only — never a document image."""
    photo = st.session_state.get("captured_photo")
    if photo:
        st.image(photo, use_container_width=True, caption=caption)
    else:
        rash_placeholder(unusable=fallback_unusable, caption=caption)


def emergency_note() -> None:
    st.markdown(
        '<p class="vx-muted" style="text-align:center;color:#B91C1C;">'
        "Emergency? For chest pain or breathing difficulty — press Emergency Assistance or call <strong>108</strong>."
        "</p>",
        unsafe_allow_html=True,
    )
