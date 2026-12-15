/**
 * Shared HTTP client wrapper for communicating with the FastAPI backend.
 */

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1';

export class ApiError extends Error {
  /**
   * Creates an ApiError with HTTP status code and server detail message.
   *
   * @param {string} message - Human-readable error message.
   * @param {number} status - HTTP status code returned by the API.
   */
  constructor(message, status) {
    super(message);
    this.name = 'ApiError';
    this.status = status;
  }
}

/**
 * Extracts a readable error message from a FastAPI error JSON payload.
 *
 * @param {unknown} payload - Parsed JSON error response body.
 * @param {number} status - HTTP status code fallback.
 * @returns {string} Readable error description for UI display.
 */
function extractErrorMessage(payload, status) {
  if (payload && typeof payload === 'object') {
    if (typeof payload.detail === 'string') {
      return payload.detail;
    }
    if (Array.isArray(payload.detail) && payload.detail.length > 0) {
      const firstIssue = payload.detail[0];
      if (firstIssue && typeof firstIssue.msg === 'string') {
        return firstIssue.msg;
      }
    }
  }
  return `Ошибка запроса (код ${status}).`;
}

/**
 * Sends a JSON HTTP request to the backend API and parses the response.
 *
 * @param {string} endpoint - Relative API route starting with '/'.
 * @param {RequestInit} [options={}] - Optional fetch configuration object.
 * @returns {Promise<any>} Parsed JSON response payload.
 * @throws {ApiError} When the server responds with a non-2xx status code.
 */
export async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  });

  let payload = null;
  const contentType = response.headers.get('content-type') || '';
  if (contentType.includes('application/json')) {
    payload = await response.json();
  }

  if (!response.ok) {
    throw new ApiError(extractErrorMessage(payload, response.status), response.status);
  }

  return payload;
}
