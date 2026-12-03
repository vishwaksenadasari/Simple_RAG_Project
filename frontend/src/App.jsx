import { useState } from "react";
import Header from "./componets/Header";
import ChatWindow from "./componets/ChatWindow";
import DocumentUpload from "./componets/DocumentUpload";

function App() {
  const [document, setDocument] = useState(null);

  return (
    <div className="app">
      <Header />
      <main className="main-container">
        <DocumentUpload document={document} onUploaded={setDocument} />
        <ChatWindow key={document?.document_id ?? "empty-chat"} document={document} />
      </main>
    </div>
  );
}

export default App;