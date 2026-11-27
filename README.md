# SwarSahay – A Voice-First Assistant for Healthcare Access

## About the Project
SwarSahay is a voice-first assistant designed to help people access information about government healthcare schemes through simple questions.

It aims to make healthcare scheme information easier to understand and access, especially for users who prefer voice interaction.

## Problem Statement
People may find it difficult to understand government healthcare schemes, eligibility information, required documents, and hospital-related details. Language and accessibility barriers can make this process harder.

## Solution
SwarSahay provides a simple interface where users can:
- Ask questions using voice input.
- Type questions manually.
- Select a preferred language.
- Get information about YSR Aarogyasri and Ayushman Bharat PM-JAY.
- Access relevant official government websites.

## Technology Stack
- Frontend: React.js, Vite, CSS
- Backend: Python, Flask
- Voice Input: Web Speech API
- Voice Output: Speech Synthesis API

## Project Structure
```text
SwarSahay/
├── frontend/
└── backend/
    ├── app.py
    └── requirements.txt
```

## How to Run Locally

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Frontend
Open another terminal:
```bash
cd frontend
npm install
npm run dev
```

## Important Note
SwarSahay is a prototype that provides general scheme information and links to official government portals. It does not verify personal eligibility, process applications, or provide medical diagnosis or treatment advice.

## Future Improvements
- Improved multilingual voice responses.
- More government healthcare schemes.
- Verified and regularly updated scheme information.
- Improved accessibility features.

## Project Status
Prototype under development.