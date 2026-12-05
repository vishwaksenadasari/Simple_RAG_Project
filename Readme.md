# Simple RAG Document Assistant

Simple RAG Document Assistant is a full-stack document question-answering application. It accepts PDF documents, extracts and chunks their text, creates embeddings, stores the chunks in Qdrant, and uses Google Gemini to answer questions grounded in the uploaded document.

## Features

- Upload PDF documents up to 20 MB
- Extract text page by page, with OCR fallback for pages without readable text
- Split document text into overlapping chunks
- Generate document embeddings with Voyage AI
- Store and search document chunks in Qdrant
- Filter retrieval by the currently uploaded document
- Generate answers with Google Gemini
- Display the source document, page number, and matching text for each answer
- Responsive React chat interface

## Tech Stack

### Frontend

- React 19
- Vite
- Axios
- ESLint

### Backend

- Python
- FastAPI
- PyMuPDF
- Voyage AI
- Qdrant
- Google Gen AI SDK
- Uvicorn

## How It Works

1. A PDF is uploaded through the React interface.
2. PyMuPDF extracts text from each page.
3. The backend divides each page's text into chunks of 2,000 characters with a 200-character overlap.
4. Voyage AI creates embeddings for every chunk.
5. Qdrant stores the vectors and payload metadata, including the document ID, name, page number, chunk index, and text.
6. A user's question is converted into an embedding.
7. Qdrant returns the three most relevant chunks, optionally restricted to the selected document.
8. Gemini generates an answer using only the retrieved context.

## Project Structure

```text
simple-rag/
|-- backend/
|   |-- app/
|   |   |-- routes/       # FastAPI upload and chat endpoints
|   |   |-- services/     # PDF, chunking, embedding, vector, and LLM services
|   |   |-- rag/          # Document ingestion and question-answer pipeline
|   |   |-- config.py
|   |   |-- main.py
|   |   `-- schemas.py
|   |-- requirements.txt
|   `-- test_*.py
`-- frontend/
    |-- src/
    |   |-- componets/     # Upload and chat components
    |   |-- App.jsx
    |   |-- api.js
    |   `-- main.jsx
    `-- package.json
```

## Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer
- npm
- A Voyage AI API key
- A Google Gemini API key
- A Qdrant instance, such as Qdrant Cloud or a local Qdrant server
- Tesseract OCR for scanned or image-only PDFs

## Environment Variables

Create `backend/.env` with the following variables:

```env
VOYAGE_API_KEY=your-voyage-api-key
VOYAGE_MODEL=voyage-4-lite
GEMINI_API_KEY=your-gemini-api-key
GEMINI_MODEL=your-gemini-model-name
QDRANT_URL=https://your-qdrant-instance.example.com
```

Variable reference:

| Variable | Required | Description |
|---|---:|---|
| `VOYAGE_API_KEY` | Yes | Authentication key for Voyage AI embeddings |
| `VOYAGE_MODEL` | No | Voyage embedding model; defaults to `voyage-4-lite` |
| `GEMINI_API_KEY` | Yes | Authentication key for Google Gemini |
| `GEMINI_MODEL` | Yes | Gemini model used to generate answers |
| `QDRANT_URL` | Yes | URL of the Qdrant instance |

The frontend can optionally use `VITE_API_BASE_URL` to override the backend URL:

```env
VITE_API_BASE_URL=http://localhost:8000
```

## Setup and Installation

### 1. Clone the repository

```powershell
git clone https://github.com/vishwaksenadasari/Simple_RAG_Project.git
cd Simple_RAG_Project
```

### 2. Start the backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create `backend/.env`, then start the API:

```powershell
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. FastAPI documentation is available at `http://localhost:8000/docs`.

### 3. Start the frontend

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in a browser.

## Local Qdrant Option

If Docker is available, Qdrant can be started locally:

```powershell
docker run -p 6333:6333 qdrant/qdrant
```

Set `QDRANT_URL=http://localhost:6333` in `backend/.env`.

## Usage

1. Select a PDF and upload it.
2. Wait until the backend reports the number of pages and chunks indexed.
3. Enter a question in the chat box.
4. Review the generated answer and expand **Sources** to inspect the matching document text.

The application currently searches only the uploaded document selected in the interface.

## API Reference

### Check API status

```http
GET /
```

Response:

```json
{
  "message": "Simple RAG API is running"
}
```

### Health check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

### Upload a PDF

```http
POST /upload
Content-Type: multipart/form-data
```

Form field:

- `file`: PDF file, maximum 20 MB

Example response:

```json
{
  "document_id": "d2c1e0a2-...",
  "document_name": "notes.pdf",
  "total_pages": 12,
  "total_chunks": 35,
  "status": "success"
}
```

### Ask a question

```http
POST /api/chat
Content-Type: application/json
```

Request body:

```json
{
  "question": "What is the main topic of this document?",
  "document_id": "d2c1e0a2-..."
}
```

`document_id` is optional. When omitted, retrieval searches the entire Qdrant collection.

## Development Commands

### Backend

```powershell
cd backend
uvicorn app.main:app --reload
```

Run a backend test script:

```powershell
python test_ingestion.py
python test_retrival.py
```

### Frontend

```powershell
cd frontend
npm run dev
npm run build
npm run lint
npm run preview
```

## Known Limitations

- The backend accepts PDF files only.
- Uploaded files are temporary and removed after indexing.
- Qdrant is used as the persistent vector store.
- Ingestion does not expose a list or delete operation for previously uploaded documents.
- OCR quality depends on the available Tesseract installation and image quality.
- The chat UI keeps conversation state in the browser and starts a fresh chat after a different document is uploaded.

## Troubleshooting

### The frontend cannot reach the backend

- Confirm the backend is running at `http://localhost:8000`.
- Confirm `VITE_API_BASE_URL` is correct when configured.
- Confirm CORS remains enabled for `http://localhost:5173`.

### PDF upload fails

- Use a valid `.pdf` file.
- Keep the file at or below 20 MB.
- Confirm the backend has a valid Voyage API key and can reach Qdrant.

### Gemini requests fail

- Confirm `GEMINI_API_KEY` and `GEMINI_MODEL` are set in `backend/.env`.
- Confirm the selected model is available to the configured Google account.

### Qdrant connection fails

- Confirm `QDRANT_URL` includes the protocol and port.
- For a local server, confirm port `6333` is available.
- For Qdrant Cloud, confirm the instance URL is correct.