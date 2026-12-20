import { useEffect, useRef, useState } from "react";
import ChatMessage from "../components/ChatMessage.jsx";
import Icon from "../components/Icon.jsx";
import { sendRagQuestion } from "../services/api.js";

function currentTime() {
  return new Intl.DateTimeFormat(undefined, { hour: "numeric", minute: "2-digit" }).format(new Date());
}

export default function ChatPage() {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const bottomRef = useRef(null);
  const inputRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages, loading]);

  const submitQuestion = async (event) => {
    event?.preventDefault();
    const submittedQuestion = question.trim();
    if (!submittedQuestion || loading) {
      if (!submittedQuestion) setError("Enter a question before sending.");
      return;
    }
    if (submittedQuestion.length > 2000) {
      setError("Questions must be 2,000 characters or fewer.");
      return;
    }

    setError("");
    setQuestion("");
    setLoading(true);
    setMessages((current) => [...current, {
      role: "user", content: submittedQuestion, time: currentTime(),
    }]);

    try {
      const result = await sendRagQuestion(submittedQuestion);
      setMessages((current) => [...current, {
        role: "assistant", content: result.answer, sources: result.sources, time: currentTime(),
      }]);
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
      event.preventDefault();
      submitQuestion();
    }
  };

  return (
    <div className="chat-page">
      <div className="chat-context-bar">
        <span className="context-indicator" /><span>Answers are grounded in your uploaded documents</span>
      </div>
      <div className="chat-scroll-area" aria-live="polite">
        {messages.length === 0 && (
          <div className="chat-empty-state">
            <div className="chat-empty-icon"><Icon name="sparkle" size={25} /></div>
            <h2>Ask your knowledge base</h2>
            <p>Ask a question about your uploaded documents. Answers include source pages when available.</p>
            <div className="chat-suggestions" aria-label="Example question prompts">
              <span>Try asking</span><div>What are the key points in my documents?</div><div>Summarize the main findings</div>
            </div>
          </div>
        )}
        {messages.map((message, index) => <ChatMessage key={`${message.role}-${index}`} message={message} />)}
        {loading && <ChatMessage message={{ role: "assistant", pending: true }} />}
        <div ref={bottomRef} />
      </div>
      <div className="chat-compose-area">
        {error && <div className="chat-error" role="alert">{error}</div>}
        <form className="chat-composer" onSubmit={submitQuestion}>
          <textarea
            ref={inputRef}
            value={question}
            onChange={(event) => { setQuestion(event.target.value); if (error) setError(""); }}
            onKeyDown={handleKeyDown}
            placeholder="Ask a question about your documents..."
            aria-label="Question"
            rows={1}
            maxLength={2000}
            disabled={loading}
          />
          <div className="composer-footer">
            <span className="composer-hint">Enter to send · Shift + Enter for a new line</span>
            <div className="composer-actions">
              <span className="character-count">{question.length}/2000</span>
              <button className="send-button" type="submit" disabled={loading || !question.trim()} aria-label="Send question">
                {loading ? <span className="button-spinner" /> : <Icon name="send" size={17} />}
              </button>
            </div>
          </div>
        </form>
        <p className="chat-disclaimer">Answers are generated from your documents and may require verification.</p>
      </div>
    </div>
  );
}
