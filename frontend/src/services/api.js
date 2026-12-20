const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || "http://localhost:8000").replace(/\/+$/, "");

export class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

async function getErrorMessage(response) {
  try {
    const body = await response.json();
    if (typeof body.detail === "string") return body.detail;
    if (typeof body.message === "string") return body.message;
    return `Request failed with status ${response.status}.`;
  } catch {
    return `Request failed with status ${response.status}.`;
  }
}

async function request(path, options) {
  let response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, options);
  } catch {
    throw new ApiError(`Could not connect to the backend at ${API_BASE_URL}. Check that it is running and try again.`);
  }

  if (!response.ok) {
    throw new ApiError(await getErrorMessage(response), response.status);
  }

  return response.json();
}

export function getHealth() {
  return request("/health");
}

export function getDocumentStats() {
  return request("/api/documents/stats");
}

export function sendRagQuestion(question) {
  return request("/api/rag/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
}

export function uploadDocument(file, onProgress) {
  return new Promise((resolve, reject) => {
    const formData = new FormData();
    formData.append("file", file);

    const xhr = new XMLHttpRequest();
    xhr.open("POST", `${API_BASE_URL}/api/documents/upload`);
    xhr.upload.addEventListener("progress", (event) => {
      if (event.lengthComputable) onProgress(Math.round((event.loaded / event.total) * 100));
    });
    xhr.addEventListener("load", () => {
      if (xhr.status < 200 || xhr.status >= 300) {
        let message = `Upload failed with status ${xhr.status}.`;
        try {
          const body = JSON.parse(xhr.responseText);
          if (typeof body.detail === "string") message = body.detail;
        } catch {
          // Keep the explicit HTTP status message when the response is not JSON.
        }
        reject(new ApiError(message, xhr.status));
        return;
      }

      try {
        resolve(JSON.parse(xhr.responseText));
      } catch {
        reject(new ApiError("The backend returned an invalid upload response."));
      }
    });
    xhr.addEventListener("error", () => {
      reject(new ApiError(`Could not connect to the backend at ${API_BASE_URL}. Check that it is running and try again.`));
    });
    xhr.addEventListener("abort", () => reject(new ApiError("The upload was cancelled.")));
    xhr.send(formData);
  });
}

export function getApiBaseUrl() {
  return API_BASE_URL;
}
