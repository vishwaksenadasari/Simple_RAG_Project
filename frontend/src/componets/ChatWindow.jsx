import { useEffect, useRef, useState } from "react";
import { askQuestion } from "../api";
import ChatMessage from "./ChatMessage";

function ChatWindow({ document }) {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [error, setError] = useState("");
  const [isSending, setIsSending] = useState(false);
  const messagesEnd = useRef(null);

  useEffect(() => {
    messagesEnd.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isSending]);

  async function handleSubmit(event) {
    event.preventDefault();
    const trimmedQuestion = question.trim();

    if (!trimmedQuestion || !document || isSending) {
      return;
    }

    setError("");
    setQuestion("");
    setMessages((currentMessages) => [
      ...currentMessages,
      { role: "user", content: trimmedQuestion },
    ]);
    setIsSending(true);

    try {
      const response = await askQuestion(
        trimmedQuestion,
        document.document_id
      );
      setMessages((currentMessages) => [
        ...currentMessages,
        {
          role: "assistant",
          content: response.answer,
          sources: response.sources,
        },
      ]);
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setIsSending(false);
    }
  }

  return (
    <section className="chat-window" aria-labelledby="chat-heading">
      <div className="chat-heading">
        <div>
          <h2 id="chat-heading">Chat with your document</h2>
          <p className="muted">
            {document
              ? `Using ${document.document_name}`
              : "Upload a PDF to start asking questions."}
          </p>
        </div>
      </div>

      <div className="messages" aria-live="polite" aria-busy={isSending}>
        {messages.length === 0 ? (
          <p className="empty-chat">
            {document
              ? "Ask a question about the uploaded document."
              : "Your conversation will appear here after you upload a PDF."}
          </p>
        ) : (
          messages.map((message, index) => (
            <ChatMessage key={`${message.role}-${index}`} message={message} />
          ))
        )}
        {isSending && <p className="loading-message">Waiting for an answer…</p>}
        <div ref={messagesEnd} />
      </div>

      {error && (
        <p className="error-message" role="alert">
          {error}
        </p>
      )}

      <form className="chat-form" onSubmit={handleSubmit}>
        <label className="visually-hidden" htmlFor="question">
          Ask a question about the document
        </label>
        <textarea
          id="question"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder={
            document ? "Ask a question…" : "Upload a PDF to enable chat"
          }
          maxLength={500}
          rows={2}
          disabled={!document || isSending}
        />
        <button
          type="submit"
          disabled={!document || !question.trim() || isSending}
        >
          {isSending ? "Sending…" : "Send"}
        </button>
      </form>
      <p className="muted input-hint">Maximum 500 characters.</p>
    </section>
  );
}

export default ChatWindow