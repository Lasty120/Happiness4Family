/**
 * API helpers for user registration and landing page summary requests.
 */

import { apiRequest } from './client';

/**
 * Fetches landing page summary metrics including selected services count.
 *
 * @param {number} [selectedCount=1] - Current number of selected services.
 * @returns {Promise<{brand_name: string, selected_count: number, available_services_count: number, registered_families_count: number}>} Summary response payload.
 */
export async function fetchHomeSummary(selectedCount = 1) {
  return apiRequest(`/home/summary?selected_count=${encodeURIComponent(selectedCount)}`);
}

/**
 * Submits user registration details to create a new account.
 *
 * @param {{fullName: string, email: string, phoneNumber: string, identificationNumber: string}} formValues - Registration form input values.
 * @returns {Promise<{id: number, full_name: string, email: string, phone_number: string, identification_number: string, created_at: string}>} Created user profile from the backend.
 */
export async function registerUser(formValues) {
  return apiRequest('/users/register', {
    method: 'POST',
    body: JSON.stringify({
      full_name: formValues.fullName,
      email: formValues.email,
      phone_number: formValues.phoneNumber,
      identification_number: formValues.identificationNumber,
    }),
  });
}
