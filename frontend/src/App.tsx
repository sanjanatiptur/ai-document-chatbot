import { useState } from "react";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    setLoading(true);
    setMessages([...messages, { role: "user", content: question }]);
    const response = await fetch("http://127.0.0.1:8000/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      question: question
    })
    });

    const data = await response.json();

    setMessages(prev => [
      ...prev,
      { role: "assistant", content: data.answer }
    ]);
    setLoading(false)
    setQuestion("");
  };

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      
      <h1>AI Document Chatbot</h1>
        <div style={{ marginBottom: "30px" }}>
        {messages.map((msg, index) => (
          <div
            key={index}
            style={{
              display: "flex",
              justifyContent: msg.role === "user" ? "flex-end" : "flex-start",
              marginBottom: "10px"
            }}
          >
            <div
              style={{
                backgroundColor: msg.role === "user" ? "#DCF8C6" : "#F1F0F0",
                padding: "10px",
                borderRadius: "10px",
                maxWidth: "60%"
              }}
            >
              {msg.content}
            </div>
          </div>
        ))}
        </div>
      {loading && <p>Thinking...</p>}
      <input
        type="text"
        placeholder="Ask a question..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        style={{ width: "400px", padding: "10px" }}
        />

      <button 
        onClick={askQuestion}
        style={{ marginLeft: "10px", padding: "10px" }}>
        Ask
      </button>

      <p>Question: {question}</p>
    </div>

  );
}

export default App;
