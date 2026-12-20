import Icon from "./Icon.jsx";
import SourceReferences from "./SourceReferences.jsx";

export default function ChatMessage({ message }) {
  const isUser = message.role === "user";
  return (
    <article className={`chat-message${isUser ? " message-user" : " message-assistant"}`}>
      <div className={`message-avatar${isUser ? " user-avatar" : ""}`}>
        {isUser ? "Y" : <Icon name="sparkle" size={17} />}
      </div>
      <div className="message-content">
        <div className="message-author">{isUser ? "You" : "Knowledge Assistant"}<span>{message.time}</span></div>
        <div className="message-bubble">
          {message.pending ? <span className="typing-indicator"><i /><i /><i /><span>Searching your knowledge base</span></span> : message.content}
        </div>
        {!isUser && !message.pending && <SourceReferences sources={message.sources} />}
      </div>
    </article>
  );
}
