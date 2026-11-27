
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to SwarSahay Backend!",
        "status": "Running successfully"
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "SwarSahay API is working!"
    })


@app.route("/api/ask", methods=["POST"])
def ask_question():

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").lower().strip()

    if not question:
        return jsonify({
            "answer": "Please enter a question.",
            "official_link": ""
        }), 400

    # Detect language
    if any(word in question for word in [
        "आयुष्मान", "भारत योजना", "क्या", "कैसे", "पात्रता"
    ]):
        language = "hindi"

    elif any(word in question for word in [
        "ఆరోగ్యశ్రీ", "ఏమిటి", "ఎలా", "అర్హత"
    ]):
        language = "telugu"

    else:
        language = "english"

    # Identify healthcare scheme
    if any(word in question for word in [
        "aarogyasri", "ysr", "ఆరోగ్యశ్రీ"
    ]):
        scheme = "YSR Aarogyasri"
        link = "https://www.ysraarogyasri.ap.gov.in/"

    elif any(word in question for word in [
        "ayushman", "pmjay", "आयुष्मान",
        "भारत योजना"
    ]):
        scheme = "Ayushman Bharat PM-JAY"
        link = "https://pmjay.gov.in/"

    else:
        scheme = ""
        link = ""

    # Check eligibility question
    is_eligibility = any(word in question for word in [
        "eligibility", "eligible", "qualify",
        "पात्रता", "योग्य", "అర్హత"
    ])

    if scheme == "YSR Aarogyasri":

        if language == "hindi":
            answer = (
                "वाईएसआर आरोग्यश्री आंध्र प्रदेश सरकार की "
                "एक स्वास्थ्य योजना है। पात्र लाभार्थियों को "
                "इस योजना के अंतर्गत शामिल स्वास्थ्य सेवाओं "
                "का लाभ मिल सकता है। अधिक जानकारी के लिए "
                "आधिकारिक वेबसाइट देखें।"
            )

            if is_eligibility:
                answer = (
                    "वाईएसआर आरोग्यश्री की पात्रता की पुष्टि "
                    "के लिए आधिकारिक वेबसाइट देखें या संबंधित "
                    "सरकारी स्वास्थ्य कार्यालय से संपर्क करें। "
                    "SwarSahay आपकी व्यक्तिगत पात्रता की पुष्टि "
                    "नहीं कर सकता।"
                )

        elif language == "telugu":
            answer = (
                "వైఎస్ఆర్ ఆరోగ్యశ్రీ ఆంధ్రప్రదేశ్ ప్రభుత్వ "
                "ఆరోగ్య పథకం. అర్హులైన లబ్ధిదారులకు ఈ "
                "పథకం కింద అందుబాటులో ఉన్న ఆరోగ్య సేవలు "
                "లభిస్తాయి. మరిన్ని వివరాలకు అధికారిక "
                "వెబ్‌సైట్‌ను సందర్శించండి."
            )

            if is_eligibility:
                answer = (
                    "వైఎస్ఆర్ ఆరోగ్యశ్రీ అర్హత వివరాల కోసం "
                    "అధికారిక వెబ్‌సైట్‌ను సందర్శించండి లేదా "
                    "ప్రభుత్వ ఆరోగ్య కార్యాలయాన్ని సంప్రదించండి. "
                    "SwarSahay మీ వ్యక్తిగత అర్హతను నిర్ధారించలేదు."
                )

        else:
            answer = (
                "YSR Aarogyasri is a government health scheme "
                "in Andhra Pradesh. Eligible beneficiaries can "
                "access covered healthcare services."
            )

            if is_eligibility:
                answer = (
                    "For YSR Aarogyasri eligibility verification, "
                    "visit the official website or contact the "
                    "concerned government health office. "
                    "SwarSahay cannot confirm personal eligibility."
                )

    elif scheme == "Ayushman Bharat PM-JAY":

        if language == "hindi":
            answer = (
                "आयुष्मान भारत प्रधानमंत्री जन आरोग्य योजना "
                "भारत सरकार की स्वास्थ्य कवरेज योजना है। "
                "पात्र परिवारों को इस योजना के अंतर्गत "
                "शामिल अस्पतालों में स्वास्थ्य सेवाओं का "
                "लाभ मिल सकता है। अधिक जानकारी के लिए "
                "आधिकारिक वेबसाइट देखें।"
            )

            if is_eligibility:
                answer = (
                    "आप राष्ट्रीय स्वास्थ्य प्राधिकरण के "
                    "आधिकारिक लाभार्थी पोर्टल पर अपनी पात्रता "
                    "जांच सकते हैं। सहायता के लिए 14555 पर "
                    "कॉल करें। SwarSahay आपकी व्यक्तिगत "
                    "पात्रता की पुष्टि नहीं कर सकता।"
                )
                link = "https://beneficiary.nha.gov.in/"

        elif language == "telugu":
            answer = (
                "ఆయుష్మాన్ భారత్ ప్రధానమంత్రి జన్ ఆరోగ్య "
                "యోజన భారత ప్రభుత్వ ఆరోగ్య కవరేజ్ పథకం. "
                "అర్హులైన కుటుంబాలు ఈ పథకం కింద "
                "ఆసుపత్రి సేవలను పొందవచ్చు. మరిన్ని "
                "వివరాలకు అధికారిక వెబ్‌సైట్‌ను సందర్శించండి."
            )

            if is_eligibility:
                answer = (
                    "అధికారిక లబ్ధిదారుల పోర్టల్‌లో మీ అర్హతను "
                    "తనిఖీ చేసుకోవచ్చు. సహాయం కోసం 14555 "
                    "నంబర్‌కు కాల్ చేయండి. SwarSahay మీ "
                    "వ్యక్తిగత అర్హతను నిర్ధారించలేదు."
                )
                link = "https://beneficiary.nha.gov.in/"

        else:
            answer = (
                "Ayushman Bharat PM-JAY is a Government of "
                "India health coverage scheme for eligible "
                "families. Visit the official website for details."
            )

            if is_eligibility:
                answer = (
                    "Check your eligibility through the official "
                    "National Health Authority beneficiary portal "
                    "or call 14555 for assistance. SwarSahay "
                    "cannot confirm personal eligibility."
                )
                link = "https://beneficiary.nha.gov.in/"

    else:
        if language == "hindi":
            answer = (
                "मैं आपको वाईएसआर आरोग्यश्री और आयुष्मान "
                "भारत प्रधानमंत्री जन आरोग्य योजना के बारे "
                "में जानकारी दे सकता हूँ। कृपया योजना का नाम बताएं।"
            )

        elif language == "telugu":
            answer = (
                "నేను వైఎస్ఆర్ ఆరోగ్యశ్రీ మరియు ఆయుష్మాన్ "
                "భారత్ పథకాల గురించి సమాచారం అందించగలను. "
                "దయచేసి పథకం పేరును పేర్కొనండి."
            )

        else:
            answer = (
                "I can help you with YSR Aarogyasri and "
                "Ayushman Bharat PM-JAY. Please mention "
                "which scheme you want to know about."
            )

    return jsonify({
        "question": question,
        "scheme": scheme,
        "language": language,
        "answer": answer,
        "official_link": link
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
