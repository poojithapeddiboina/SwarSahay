
import "./App.css";
import React, { useState } from "react";

function App() {

  const clearConversation = () => {
  setMessage("");
  setReply("");
  setSchemeLink("");
  setTypedQuestion("");
  window.speechSynthesis.cancel();
};
  const [typedQuestion, setTypedQuestion] = React.useState("");
  const [schemeLink, setSchemeLink] = React.useState("");
  const [selectedLanguage, setSelectedLanguage] = React.useState("en-IN");

    const [message, setMessage] = React.useState("");
  const [reply, setReply] = React.useState("");

 
const handleTextSubmit = async () => {
  const question = typedQuestion.trim();

  if (!question) {
    alert("Please enter your question.");
    return;
  }

  setMessage(question);
  setReply("Finding information...");
  setSchemeLink("");

  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/ask",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.answer || "Something went wrong.");
    }

    setReply(data.answer);
    setSchemeLink(data.official_link);

    const speech = new SpeechSynthesisUtterance(data.answer);
    speech.lang = "en-IN";
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(speech);

  } catch (error) {
    console.error(error);
    setReply(
      "Unable to connect to SwarSahay server. Please try again."
    );
  }
};


  const startListening = () => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      alert("Please use Google Chrome for voice recognition.");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = selectedLanguage;
    recognition.continuous = false;
    recognition.interimResults = false;

 
recognition.onresult = async (event) => {
  const spokenText = event.results[0][0].transcript;

  setMessage(spokenText);
  setReply("Finding information...");
  setSchemeLink("");

  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/ask",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: spokenText,
        }),
      }
    );

    const data = await response.json();

    if (!response.ok) {
      throw new Error("Unable to process your question.");
    }

    setReply(data.answer);
    setSchemeLink(data.official_link);

    const speech = new SpeechSynthesisUtterance(data.answer);
    speech.lang = "en-IN";

    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(speech);

  } catch (error) {
    console.error(error);
    setReply("Unable to connect to the server. Please try again.");
  }
};


    recognition.onerror = () => {
      setReply("Sorry, I couldn't hear you. Please try again.");
    };

    recognition.start();
  };
  return (
    <div className="app">
      <nav className="navbar">
        <h2 className="logo">🌿 SwarSahay</h2>
        <span className="nav-tag">Healthcare for Everyone</span>
      </nav>

      <main className="hero">
        <div className="hero-content">
          <span className="tag">YOUR HEALTHCARE, YOUR LANGUAGE</span>

          <h1>
            Healthcare help,
            <br />
            just a <span>conversation</span> away.
          </h1>

          <p>
            Discover government healthcare schemes, understand
            eligibility and find the support you need — simply
            by speaking in your language.
          </p>

          <div className="language">
            <label htmlFor="language">Choose your language</label>
            <select
  value={selectedLanguage}
  onChange={(e) => setSelectedLanguage(e.target.value)}
>
  <option value="en-IN">English</option>
  <option value="te-IN">తెలుగు</option>
  <option value="hi-IN">हिन्दी</option>
</select>
          </div>

          <button className="start-button" onClick={startListening}>
  🎙️ Start Speaking
</button>



{/* Text input */}
<div className="text-input-area">
  <input
    type="text"
    placeholder="Type your healthcare question..."
    value={typedQuestion}
    onChange={(e) => setTypedQuestion(e.target.value)}
  />

  <button onClick={handleTextSubmit}>
    Send
  </button>
</div>

{message && (
  <div className="response-area">
    <h4>Your question</h4>
    <p>{message}</p>

    <h4>SwarSahay Response</h4>
    <p>{reply}</p>

    {schemeLink && (
      <a href={schemeLink} target="_blank" rel="noreferrer">
        Visit Official Government Website →
      </a>
    )}

    <button
  className="clear-button"
  onClick={clearConversation}
>
  Clear Conversation
</button>
  </div>
)}

          <p className="note">
            No complicated forms. Just speak naturally.
          </p>
        </div>

        <div className="hero-card">
          <div className="card-icon">🎙️</div>
          <h3>How can I help you today?</h3>
          <p>Ask me about government healthcare schemes.</p>
          <div className="example">
            "What health schemes are available for my family?"
          </div>
          <span className="status">● Ready to assist</span>
        </div>
      </main>

      <footer>
        SwarSahay — Making healthcare information accessible to all.
      </footer>
    </div>
  );
}

export default App;
