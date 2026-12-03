function ChatMessage({ message }) {
  const isUser = message.role === "user";

  return (
    <article
      className={`message ${isUser ? "message-user" : "message-assistant"}`}
    >
      <p className="message-label">{isUser ? "You" : "Assistant"}</p>
      <p className="message-content">{message.content}</p>
      {message.sources?.length > 0 && (
        <details className="message-sources">
          <summary>Sources ({message.sources.length})</summary>
          <ul>
            {message.sources.map((source, index) => (
              <li
                key={`${source.document_name}-${source.page_number}-${source.chunk_index}-${index}`}
              >
                <strong>{source.document_name}</strong>, page{" "}
                {source.page_number}
                <p>{source.text}</p>
              </li>
            ))}
          </ul>
        </details>
      )}
    </article>
  );
}

export default ChatMessage;