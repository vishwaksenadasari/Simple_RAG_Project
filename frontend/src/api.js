import axios from "axios";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000"
).replace(/\/+$/, "");

const api = axios.create({
  baseURL: API_BASE_URL,
});

async function request(config) {
  try {
    const response = await api.request(config);
    return response.data;
  } catch (error) {
    if (!axios.isAxiosError(error)) {
      throw error;
    }

    if (!error.response) {
      throw new Error(
        "Could not reach the backend. Check that the backend server is running.",
        { cause: error }
      );
    }

    const detail = error.response.data?.detail;
    const message = Array.isArray(detail)
      ? detail.map((item) => item.msg).join(", ")
      : typeof detail === "string"
        ? detail
        : `Request failed with status ${error.response.status}.`;

    throw new Error(message, { cause: error });
  }
}

export function uploadDocument(file) {
  const formData = new FormData();
  formData.append("file", file);

  return request({
    method: "POST",
    url: "/upload",
    data: formData,
  });
}

export function askQuestion(question, documentId) {
  return request({
    method: "POST",
    url: "/api/chat",
    data: {
      question,
      document_id: documentId,
    },
  });
}
