import { useState, useRef, useEffect } from "react";

const API_BASE = "http://127.0.0.1:8000/api";

function getSessionId() {
  let id = localStorage.getItem("rag_session_id");

  if (!id) {
    id = "session-" + Math.random().toString(36).slice(2, 10);
    localStorage.setItem("rag_session_id", id);
  }

  return id;
}

function safeText(value) {
  if (value === null || value === undefined) return "";
  if (typeof value === "string") return value;
  if (typeof value === "number" || typeof value === "boolean") return String(value);
  try {
    return JSON.stringify(value, null, 2);
  } catch {
    return String(value);
  }
}

function safeSources(value) {
  if (!Array.isArray(value)) return [];
  return value.map((source) => safeText(source));
}

/*
 * Strip markdown formatting so answers read like natural writing,
 * not raw LLM markdown (**bold**, # headers, bullet dashes, backticks).
 */
function cleanAnswerText(value) {
  let text = safeText(value);

  text = text.replace(/\*\*(.*?)\*\*/g, "$1");
  text = text.replace(/\*(.*?)\*/g, "$1");
  text = text.replace(/^#{1,6}\s+/gm, "");
  text = text.replace(/^[-*]\s+/gm, "• ");
  text = text.replace(/`([^`]+)`/g, "$1");

  return text.trim();
}

/*
 * Shorten a full file path down to just the filename,
 * so sources read like "lecture4_Hashing.pdf" instead of
 * a full Windows path.
 */
function friendlySourceName(source) {
  const parts = source.split(/[\\/]/);
  return parts[parts.length - 1] || source;
}

export default function App() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [connected, setConnected] = useState(null);

  const bottomRef = useRef(null);
  const textareaRef = useRef(null);

  useEffect(() => {
    checkConnection();
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
      textareaRef.current.style.height =
        Math.min(textareaRef.current.scrollHeight, 140) + "px";
    }
  }, [question]);

  async function checkConnection() {
    try {
      const response = await fetch(`${API_BASE}/chat/`, { method: "OPTIONS" });
      setConnected(
        response.ok ||
          response.status === 405 ||
          response.status === 401 ||
          response.status === 403
      );
    } catch (error) {
      console.error("Connection check failed:", error);
      setConnected(false);
    }
  }

  async function sendQuestion() {
    const q = question.trim();
    if (!q || loading) return;

    setMessages((prev) => [...prev, { role: "user", text: q }]);
    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE}/chat/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({ question: q, session_id: getSessionId() }),
      });

      const contentType = response.headers.get("content-type") || "";

      if (!contentType.includes("application/json")) {
        const text = await response.text();
        console.error("Backend returned non-JSON response:", text);
        throw new Error(`Backend returned ${response.status} ${response.statusText}`);
      }

      const data = await response.json();

      if (!response.ok) {
        const errorMessage =
          data?.error || data?.detail || data?.message || "Something went wrong on the server.";
        throw new Error(safeText(errorMessage));
      }

      const answer = cleanAnswerText(
        data?.answer || "I couldn't find an answer in your course documents."
      );

      const sources = safeSources(data?.sources).map(friendlySourceName);

      setMessages((prev) => [...prev, { role: "bot", text: answer, sources }]);
    } catch (error) {
      console.error("Chat request failed:", error);
      setMessages((prev) => [
        ...prev,
        { role: "bot", text: `Request failed: ${error.message}`, error: true, sources: [] },
      ]);
    } finally {
      setLoading(false);
    }
  }

  async function clearMemory() {
    try {
      const response = await fetch(`${API_BASE}/clear/`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({ session_id: getSessionId() }),
      });

      if (!response.ok) {
        console.error("Clear memory failed:", response.status);
        return;
      }

      setMessages([]);
    } catch (error) {
      console.error("Clear chat failed:", error);
    }
  }

  function handleKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      sendQuestion();
    }
  }

  const suggestions = [
    "What is hashing?",
    "Explain sorting algorithms",
    "What is a data structure?",
    "Explain database normalization",
  ];

  return (
    <div className="app">
      <div className="background">
        <div className="orb orb-one"></div>
        <div className="orb orb-two"></div>
        <div className="orb orb-three"></div>
      </div>

      <main className="container">
        <header className="header">
          <div className="brand">
            <div className="logo">
              <span>✦</span>
            </div>
            <div>
              <h1>Student Ai Assistant</h1>
              <p>Ask me anything about your course materials</p>
            </div>
          </div>

          <div className="header-actions">
            <div
              className={`status ${
                connected === true ? "online" : connected === false ? "offline" : "checking"
              }`}
            >
              <span className="status-dot"></span>
              {connected === true ? "Online" : connected === false ? "Offline" : "Connecting..."}
            </div>

            <button className="clear-button" onClick={clearMemory} title="Start a fresh chat">
              <span>↻</span>
              New chat
            </button>
          </div>
        </header>

        <section className="chat-card">
          {messages.length === 0 ? (
            <div className="welcome">
              <div className="welcome-icon">✦</div>
              <h2>Hey, what are we studying today?</h2>
              <p>
                Ask a question about your lectures, notes, or study guide — I'll pull the
                answer straight from your course material.
              </p>

              <div className="suggestions">
                {suggestions.map((suggestion) => (
                  <button key={suggestion} onClick={() => setQuestion(suggestion)}>
                    <span>✦</span>
                    {suggestion}
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`message-row ${
                    message.role === "user" ? "user-row" : "bot-row"
                  }`}
                >
                  {message.role === "bot" && <div className="avatar bot-avatar">✦</div>}

                  <div
                    className={`message ${
                      message.role === "user" ? "user-message" : "bot-message"
                    } ${message.error ? "error-message" : ""}`}
                  >
                    <div className="message-text">{safeText(message.text)}</div>

                    {Array.isArray(message.sources) && message.sources.length > 0 && (
                      <div className="sources">
                        {message.sources.map((source, sourceIndex) => (
                          <div key={sourceIndex} className="source-chip">
                            📄 {safeText(source)}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>

                  {message.role === "user" && <div className="avatar user-avatar">You</div>}
                </div>
              ))}

              {loading && (
                <div className="message-row bot-row">
                  <div className="avatar bot-avatar">✦</div>
                  <div className="message bot-message">
                    <div className="typing">
                      <span></span>
                      <span></span>
                      <span></span>
                    </div>
                  </div>
                </div>
              )}

              <div ref={bottomRef}></div>
            </div>
          )}
        </section>

        <div className="input-section">
          <div className="input-wrapper">
            <textarea
              ref={textareaRef}
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Type your question..."
              rows={1}
              disabled={loading}
            />

            <button
              className="send-button"
              onClick={sendQuestion}
              disabled={loading || !question.trim()}
            >
              {loading ? <div className="button-loader"></div> : <span>➤</span>}
            </button>
          </div>

          <div className="input-hint">
            <span>
              Press <strong>Enter</strong> to send
            </span>
          </div>
        </div>
      </main>
    </div>
  );
}