"""Demo data matching the VINEXA design deck."""

from pathlib import Path

ASSETS = Path(__file__).parent / "assets"
WELCOME_DOCTOR = ASSETS / "welcome_doctor.png"
WELCOME_DOCTOR_CLEAN = ASSETS / "welcome_doctor_clean.png"

SESSION = {
    "id": "ATC-2026-1104",
    "site": "Hyderabad • Oxygen Homes",
    "kiosk": "ATC-HYD-01",
    "datetime": "01 Dec 2026 • 21:42 IST",
}

PATIENT = {
    "name": "Karthik R.",
    "age": 32,
    "sex": "Male",
    "complaint": "Localized rash & mild fatigue (2 days)",
    "chief_complaint": "Intense itching, localized erythematous rash on right forearm for 2 days.",
    "history": "Started ~48 hours ago after outdoor activity. No systemic symptoms or known allergies.",
}

DOCTOR = {
    "name": "Dr. Vinod Kumar Pentakota, RMP",
    "role": "Attending Physician • Hyderabad",
    "reg": "MCI-2016-41008",
    "email": "doctor@anytimeclinic.in",
}

# Exact labels as on Welcome reference (Screen 01)
LANGUAGES = [
    ("English", "🇺🇸 English"),
    ("Telugu", "🇮🇳 తెలుగు"),
    ("Hindi", "🇮🇳 हिन्दी"),
    ("Tamil", "🇮🇳 தமிழ்"),
    ("Kannada", "🇮🇳 ಕನ್ನಡ"),
]

# Welcome screen copy — changes with selected language
WELCOME_I18N = {
    "English": {
        "speech_title": "Welcome to Your AI Health Assistant!",
        "speech_body": "Let's begin your guided checkup today.",
        "get_started": "GET STARTED",
        "title": "Welcome to VINEXA™",
        "subtitle": "AI Healthcare Intelligence Platform for Any Time Clinic",
        "features": "Guided Symptom Intake • Vitals Screening • Doctor Consultation Support",
        "select_lang": "SELECT YOUR PREFERRED LANGUAGE",
        "start": "START CHECKUP →",
        "duration": "Takes approximately 10–12 minutes • No medical history required to start",
        "privacy_title": "Privacy Secured",
        "privacy": "DPDP Act Compliant • Data Encrypted",
        "rmp": "Note: All medical evaluations require Registered Medical Practitioner (RMP) review",
        "emergency": "For medical emergencies, please press Emergency Help or call 108 immediately",
        "emergency_btn": "Emergency Assistance",
        "site_line": "Site: Hyderabad • Oxygen Homes  |  Kiosk ID: ATC-HYD-01",
        "audio_on": "🔊 Audio Prompts: ON",
        "audio_off": "🔊 Audio Prompts: OFF",
        "help": "☎ Operator Help",
    },
    "Hindi": {
        "speech_title": "आपके AI स्वास्थ्य सहायक में आपका स्वागत है!",
        "speech_body": "आइए आज अपनी मार्गदर्शित जांच शुरू करें।",
        "get_started": "शुरू करें",
        "title": "VINEXA™ में आपका स्वागत है",
        "subtitle": "एनी टाइम क्लिनिक के लिए एआई हेल्थकेयर इंटेलिजेंस प्लेटफ़ॉर्म",
        "features": "मार्गदर्शित लक्षण सेवन • जीवन संकेत जांच • डॉक्टर परामर्श सहायता",
        "select_lang": "अपनी पसंदीदा भाषा चुनें",
        "start": "जांच शुरू करें →",
        "duration": "लगभग 10–12 मिनट • शुरू करने के लिए मेडिकल इतिहास आवश्यक नहीं",
        "privacy_title": "गोपनीयता सुरक्षित",
        "privacy": "DPDP अधिनियम अनुपालन • डेटा एन्क्रिप्टेड",
        "rmp": "नोट: सभी चिकित्सा मूल्यांकन के लिए पंजीकृत चिकित्सक (RMP) समीक्षा आवश्यक",
        "emergency": "आपातकाल में इमरजेंसी हेल्प दबाएँ या तुरंत 108 पर कॉल करें",
        "emergency_btn": "आपातकालीन सहायता",
        "site_line": "साइट: हैदराबाद • Oxygen Homes  |  कियोस्क ID: ATC-HYD-01",
        "audio_on": "🔊 ऑडियो प्रॉम्प्ट: चालू",
        "audio_off": "🔊 ऑडियो प्रॉम्प्ट: बंद",
        "help": "☎ ऑपरेटर सहायता",
    },
    "Telugu": {
        "speech_title": "మీ AI ఆరోగ్య సహాయకుడికి స్వాగతం!",
        "speech_body": "ఈరోజు మీ గైడెడ్ చెకప్‌ను ప్రారంభిద్దాం.",
        "get_started": "ప్రారంభించండి",
        "title": "VINEXA™ కు స్వాగతం",
        "subtitle": "ఎనీ టైమ్ క్లినిక్ కోసం AI హెల్త్‌కేర్ ఇంటెలిజెన్స్ ప్లాట్‌ఫామ్",
        "features": "మార్గదర్శక లక్షణ సేకరణ • వైటల్స్ స్క్రీనింగ్ • డాక్టర్ కన్సల్టేషన్ సపోర్ట్",
        "select_lang": "మీకు ఇష్టమైన భాషను ఎంచుకోండి",
        "start": "పరీక్ష ప్రారంభించండి →",
        "duration": "సుమారు 10–12 నిమిషాలు • ప్రారంభించడానికి వైద్య చరిత్ర అవసరం లేదు",
        "privacy_title": "గోప్యత సురక్షితం",
        "privacy": "DPDP చట్టం అనుసరణ • డేటా ఎన్క్రిప్టెడ్",
        "rmp": "గమనిక: అన్ని వైద్య మూల్యాంకనాలకు RMP సమీక్ష అవసరం",
        "emergency": "అత్యవసర పరిస్థితుల్లో ఎమర్జెన్సీ హెల్ప్ నొక్కండి లేదా 108కి కాల్ చేయండి",
        "emergency_btn": "అత్యవసర సహాయం",
        "site_line": "సైట్: హైదరాబాద్ • Oxygen Homes  |  కియోస్క్ ID: ATC-HYD-01",
        "audio_on": "🔊 ఆడియో ప్రాంప్ట్స్: ఆన్",
        "audio_off": "🔊 ఆడియో ప్రాంప్ట్స్: ఆఫ్",
        "help": "☎ ఆపరేటర్ సహాయం",
    },
    "Tamil": {
        "speech_title": "உங்கள் AI சுகாதார உதவியாளருக்கு வரவேற்கிறோம்!",
        "speech_body": "இன்று உங்கள் வழிகாட்டப்பட்ட பரிசோதனையை தொடங்குவோம்.",
        "get_started": "தொடங்கவும்",
        "title": "VINEXA™ க்கு வரவேற்கிறோம்",
        "subtitle": "எனி டைம் கிளினிக்கிற்கான AI சுகாதார நுண்ணறிவு தளம்",
        "features": "வழிகாட்டப்பட்ட அறிகுறி பதிவு • உயிர் அறிகுறி பரிசோதனை • மருத்துவர் ஆலோசனை ஆதரவு",
        "select_lang": "உங்களுக்கு விருப்பமான மொழியைத் தேர்ந்தெடுக்கவும்",
        "start": "பரிசோதனை தொடங்கு →",
        "duration": "சுமார் 10–12 நிமிடங்கள் • தொடங்க மருத்துவ வரலாறு தேவையில்லை",
        "privacy_title": "தனியுரிமை பாதுகாக்கப்பட்டது",
        "privacy": "DPDP சட்ட இணக்கம் • தரவு குறியாக்கம்",
        "rmp": "குறிப்பு: அனைத்து மருத்துவ மதிப்பீடுகளுக்கும் RMP மதிப்பாய்வு தேவை",
        "emergency": "அவசரநிலையில் எமர்ஜென்சி ஹெல்ப் அழுத்தவும் அல்லது 108ஐ அழைக்கவும்",
        "emergency_btn": "அவசர உதவி",
        "site_line": "தளம்: ஹைதராபாத் • Oxygen Homes  |  கியோஸ்க் ID: ATC-HYD-01",
        "audio_on": "🔊 ஆடியோ ப்ராம்ப்ட்ஸ்: ஆன்",
        "audio_off": "🔊 ஆடியோ ப்ராம்ப்ட்ஸ்: ஆஃப்",
        "help": "☎ ஆபரேட்டர் உதவி",
    },
    "Kannada": {
        "speech_title": "ನಿಮ್ಮ AI ಆರೋಗ್ಯ ಸಹಾಯಕಕ್ಕೆ ಸ್ವಾಗತ!",
        "speech_body": "ಇಂದು ನಿಮ್ಮ ಮಾರ್ಗದರ್ಶಿ ಪರೀಕ್ಷೆಯನ್ನು ಪ್ರಾರಂಭಿಸೋಣ.",
        "get_started": "ಪ್ರಾರಂಭಿಸಿ",
        "title": "VINEXA™ ಗೆ ಸ್ವಾಗತ",
        "subtitle": "ಎನಿ ಟೈಮ್ ಕ್ಲಿನಿಕ್‌ಗಾಗಿ AI ಹೆಲ್ತ್‌ಕೇರ್ ಇಂಟೆಲಿಜೆನ್ಸ್ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್",
        "features": "ಮಾರ್ಗದರ್ಶಿ ಲಕ್ಷಣ ಸಂಗ್ರಹ • ವೈಟಲ್ಸ್ ಸ್ಕ್ರೀನಿಂಗ್ • ವೈದ್ಯರ ಸಮಾಲೋಚನೆ ಬೆಂಬಲ",
        "select_lang": "ನಿಮ್ಮ ಆದ್ಯತೆಯ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "start": "ಪರೀಕ್ಷೆ ಪ್ರಾರಂಭಿಸಿ →",
        "duration": "ಸುಮಾರು 10–12 ನಿಮಿಷಗಳು • ಪ್ರಾರಂಭಿಸಲು ವೈದ್ಯಕೀಯ ಇತಿಹಾಸ ಅಗತ್ಯವಿಲ್ಲ",
        "privacy_title": "ಗೌಪ್ಯತೆ ಸುರಕ್ಷಿತ",
        "privacy": "DPDP ಕಾಯಿದೆ ಅನುಸರಣೆ • ಡೇಟಾ ಎನ್‌ಕ್ರಿಪ್ಟೆಡ್",
        "rmp": "ಟಿಪ್ಪಣಿ: ಎಲ್ಲಾ ವೈದ್ಯಕೀಯ ಮೌಲ್ಯಮಾಪನಗಳಿಗೆ RMP ವಿಮರ್ಶೆ ಅಗತ್ಯ",
        "emergency": "ತುರ್ತು ಪರಿಸ್ಥಿತಿಯಲ್ಲಿ ಎಮರ್ಜೆನ್ಸಿ ಹೆಲ್ಪ್ ಒತ್ತಿ ಅಥವಾ 108 ಕರೆ ಮಾಡಿ",
        "emergency_btn": "ತುರ್ತು ಸಹಾಯ",
        "site_line": "ಸೈಟ್: ಹೈದರಾಬಾದ್ • Oxygen Homes  |  ಕಿಯೋಸ್ಕ್ ID: ATC-HYD-01",
        "audio_on": "🔊 ಆಡಿಯೋ ಪ್ರಾಂಪ್ಟ್‌ಗಳು: ಆನ್",
        "audio_off": "🔊 ಆಡಿಯೋ ಪ್ರಾಂಪ್ಟ್‌ಗಳು: ಆಫ್",
        "help": "☎ ಆಪರೇಟರ್ ಸಹಾಯ",
    },
}


def welcome_copy(lang: str | None = None) -> dict:
    """Return localized welcome strings; falls back to English."""
    key = lang or "English"
    return WELCOME_I18N.get(key, WELCOME_I18N["English"])

TRANSCRIPT = (
    "I have had a mild fever and a burning dry cough since yesterday morning. "
    "Body aches, no breathing difficulty. There is an itchy red rash on my right forearm "
    "for about two days. I took Paracetamol 650mg once. No known drug allergies."
)

SYMPTOMS = [
    ("Primary Symptoms", [
        ("Dry Cough", "confirmed"),
        ("Mild Fever", "confirmed"),
        ("Body Aches", "confirmed"),
        ("Sore Throat", "unknown"),
        ("Forearm Rash / Itching", "confirmed"),
    ]),
    ("Onset & Duration", [
        ("Onset: Yesterday morning", "confirmed"),
        ("Duration: ~36–48 Hours", "confirmed"),
    ]),
    ("Severity", [
        ("Mild to Moderate", "confirmed"),
        ("No Respiratory Distress", "confirmed"),
    ]),
    ("Medications & Allergies", [
        ("Paracetamol 650mg (1 dose)", "confirmed"),
        ("No Known Drug Allergies", "confirmed"),
        ("Pre-existing Conditions", "unknown"),
    ]),
]

TRIAGE_CHECKS = [
    ("Acute chest pain / cardiac symptoms", "ABSENT"),
    ("Shortness of breath / respiratory distress", "ABSENT"),
    ("Severe sudden dizziness or confusion", "ABSENT"),
    ("High fever / systemic toxic signs", "ABSENT"),
    ("Image warning signs (rash evaluation)", "NO URGENT CUES"),
]

APPROVED_TESTS = [
    "Hemoglobin (Hb)",
    "Lipid Profile",
    "HbA1c",
    "Random Blood Sugar (RBS)",
    "Blood Pressure",
    "SpO2",
    "Temperature",
]

VITALS = {
    "bp": "122 / 80 mmHg",
    "pulse": "72 bpm",
    "spo2": "98%",
    "temp_f": "98.4 °F",
    "temp_c": "36.9 °C",
    "pi": "4.2%",
}

LABS = [
    {"name": "Hemoglobin (Hb)", "value": "13.8 g/dL", "ref": "13.5 – 17.5", "status": "NORMAL"},
    {"name": "HbA1c", "value": "5.6%", "ref": "< 5.7%", "status": "NORMAL"},
    {"name": "RBS", "value": "108 mg/dL", "ref": "70 – 140", "status": "NORMAL"},
    {"name": "Lipid Profile", "value": "Chol 178 · LDL 98 · HDL 52 · TG 142", "ref": "Within limits", "status": "NORMAL"},
]

AI = {
    "category": "Erythematous Contact Dermatitis (Probable)",
    "confidence": 84,
    "features": [
        "Erythema: Moderate-Prominent",
        "Lesion Type: Maculopapular",
        "Distribution: Localized Forearm",
        "Borders: Defined / Non-Spreading",
    ],
}

QUEUE = [
    {"id": "ATC-2026-1104", "name": "Karthik R.", "demo": "32M", "complaint": "Rash & Pruritus • POC Blood Panel", "urgency": "URGENT", "wait": "14m ago"},
    {"id": "ATC-2026-1098", "name": "Sneha P.", "demo": "41F", "complaint": "Fatigue • Elevated RBS flag", "urgency": "HIGH", "wait": "22m ago"},
    {"id": "ATC-2026-1091", "name": "Ravi K.", "demo": "55M", "complaint": "Chest discomfort triage escalate", "urgency": "CRITICAL", "wait": "8m ago"},
    {"id": "ATC-2026-1088", "name": "Ananya M.", "demo": "28F", "complaint": "Mild cough • Routine vitals", "urgency": "ROUTINE", "wait": "31m ago"},
    {"id": "ATC-2026-1075", "name": "Imran S.", "demo": "36M", "complaint": "Dermatology referral follow-up", "urgency": "REFERRED", "wait": "1h ago"},
]

RX = [
    {"Medication": "Hydrocortisone 1% Cream", "Form": "Topical", "Dosage": "Thin layer", "Frequency": "BID", "Duration": "7 days", "Qty": "1 tube"},
    {"Medication": "Cetirizine 10 mg", "Form": "Tablet", "Dosage": "10 mg", "Frequency": "OD HS", "Duration": "5 days", "Qty": "5"},
    {"Medication": "Calamine Lotion", "Form": "Lotion", "Dosage": "Apply PRN", "Frequency": "TID", "Duration": "7 days", "Qty": "1 bottle"},
]

DEVICES = [
    "Hemoglobin (Hb)",
    "Lipid Profile",
    "HbA1c",
    "RBS",
    "Blood Pressure (NIBP)",
    "SpO2",
    "Temperature",
]

AUDIT = [
    {"Timestamp": "01 Dec 2026 21:42:11", "Origin": "SYSTEM", "Event": "EVT-8841", "Message": "Patient consent recorded", "Hash": "✓"},
    {"Timestamp": "01 Dec 2026 21:44:02", "Origin": "KIOSK", "Event": "EVT-8842", "Message": "Rash photo captured & confirmed", "Hash": "✓"},
    {"Timestamp": "01 Dec 2026 21:46:18", "Origin": "DEVICE", "Event": "EVT-8843", "Message": "Vitals ingested (BP/SpO2/Temp)", "Hash": "✓"},
    {"Timestamp": "01 Dec 2026 21:48:05", "Origin": "AI", "Event": "EVT-8844", "Message": "Visual assessment generated (non-diagnostic)", "Hash": "✓"},
    {"Timestamp": "01 Dec 2026 21:50:33", "Origin": "Dr. Vinod", "Event": "EVT-8845", "Message": "Case opened in clinician portal", "Hash": "✓"},
]

PATIENT_STEPS = ["Welcome", "Consent", "Voice Intake", "Camera", "Triage", "Vitals", "Summary", "Done"]
RMP_STEPS = ["Login", "Queue", "Provenance", "Adjudication", "Sign-Off"]
CYCLE = {"confirmed": "unknown", "unknown": "denied", "denied": "confirmed"}
