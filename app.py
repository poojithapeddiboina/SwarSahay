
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

    # Identify the healthcare scheme
    if any(word in question for word in [
        "aarogyasri", "ysr", "ఆరోగ్యశ్రీ"
    ]):
        scheme = "YSR Aarogyasri"
        link = "https://www.ysraarogyasri.ap.gov.in/"

    elif any(word in question for word in [
        "ayushman", "pmjay", "ఆయుష్మాన్"
    ]):
        scheme = "Ayushman Bharat PM-JAY"
        link = "https://pmjay.gov.in/"

    else:
        scheme = ""
        link = ""

    # Understand the user's question
   
    if any(word in question for word in [
        "eligibility", "eligible", "qualify"
    ]):
        if scheme == "Ayushman Bharat PM-JAY":
            answer = (
                "You can check your Ayushman Bharat PM-JAY "
                "beneficiary eligibility through the official "
                "National Health Authority portal. You can also "
                "call the toll-free helpline 14555 for assistance. "
                "SwarSahay cannot confirm your personal eligibility."
            )
            link = "https://beneficiary.nha.gov.in/"

        elif scheme == "YSR Aarogyasri":
            answer = (
                "For YSR Aarogyasri eligibility verification, "
                "please visit the official Dr. YSR Aarogyasri "
                "Health Care Trust website or contact the "
                "concerned government health service office. "
                "SwarSahay cannot confirm your personal eligibility."
            )
            link = "https://www.ysraarogyasri.ap.gov.in/"

        else:
            answer = (
                "Please mention YSR Aarogyasri or Ayushman "
                "Bharat PM-JAY so I can guide you to the "
                "correct eligibility information."
            )

    return jsonify({
        "question": question,
        "scheme": scheme,
        "answer": answer,
        "official_link": link
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
