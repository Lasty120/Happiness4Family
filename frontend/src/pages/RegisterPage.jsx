import { useState } from 'react';
import { Link } from 'react-router-dom';
import { registerUser } from '../api/usersApi';
import registerFamilyPhoto from '../assets/register-family.jpg';
import { BrandLogo } from '../components/BrandLogo';
import './RegisterPage.css';

const INITIAL_FORM_VALUES = {
  fullName: '',
  email: '',
  phoneNumber: '',
  identificationNumber: '',
};

const FORM_FIELDS = [
  {
    id: 'fullName',
    label: 'ФИО',
    type: 'text',
    autoComplete: 'name',
    placeholder: 'Иванов Иван Иванович',
  },
  {
    id: 'email',
    label: 'E-mail',
    type: 'email',
    autoComplete: 'email',
    placeholder: 'family@example.com',
  },
  {
    id: 'phoneNumber',
    label: 'Номер телефона',
    type: 'tel',
    autoComplete: 'tel',
    placeholder: '+7 700 123 45 67',
  },
  {
    id: 'identificationNumber',
    label: 'ИИН / Номер документа',
    type: 'text',
    autoComplete: 'off',
    placeholder: '000101500123',
  },
];

/**
 * Validates registration form fields before sending data to the backend API.
 *
 * @param {{fullName: string, email: string, phoneNumber: string, identificationNumber: string}} values - Current form values.
 * @returns {string | null} Validation error message or null if input is valid.
 */
function validateForm(values) {
  if (values.fullName.trim().length < 2) {
    return 'Введите полное имя (минимум 2 символа).';
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(values.email.trim())) {
    return 'Введите корректный адрес электронной почты.';
  }
  const digitsCount = values.phoneNumber.replace(/\D/g, '').length;
  if (digitsCount < 7 || digitsCount > 15) {
    return 'Введите корректный номер телефона (от 7 до 15 цифр).';
  }
  if (values.identificationNumber.trim().length < 6) {
    return 'ИИН / номер документа должен содержать минимум 6 символов.';
  }
  return null;
}

/**
 * Renders the split-screen family registration page matching the design mockup.
 *
 * @returns {JSX.Element} Registration page component.
 */
export function RegisterPage() {
  const [formValues, setFormValues] = useState(INITIAL_FORM_VALUES);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');
  const [registeredUser, setRegisteredUser] = useState(null);

  /**
   * Updates controlled input state and clears stale validation errors.
   *
   * @param {import('react').ChangeEvent<HTMLInputElement>} event - Input change event.
   * @returns {void}
   */
  function handleInputChange(event) {
    const { name, value } = event.target;
    setFormValues((prev) => ({ ...prev, [name]: value }));
    if (errorMessage) {
      setErrorMessage('');
    }
  }

  /**
   * Handles registration form submission and calls the FastAPI backend.
   *
   * @param {import('react').FormEvent<HTMLFormElement>} event - Form submit event.
   * @returns {Promise<void>}
   */
  async function handleSubmit(event) {
    event.preventDefault();
    const validationError = validateForm(formValues);
    if (validationError) {
      setErrorMessage(validationError);
      return;
    }

    setIsSubmitting(true);
    setErrorMessage('');

    try {
      const createdUser = await registerUser(formValues);
      setRegisteredUser(createdUser);
      setFormValues(INITIAL_FORM_VALUES);
    } catch (error) {
      setErrorMessage(
        error instanceof Error
          ? error.message
          : 'Не удалось завершить регистрацию. Попробуйте позже.'
      );
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="register-page">
      <section className="register-panel">
        <div className="register-panel__inner">
          <div className="register-panel__brand">
            <BrandLogo size="lg" />
          </div>

          {registeredUser ? (
            <div className="register-success" role="status">
              <h1 className="register-success__title">Регистрация завершена</h1>
              <p className="register-success__text">
                Аккаунт для <strong>{registeredUser.full_name}</strong> успешно создан.
              </p>
              <dl className="register-success__details">
                <div>
                  <dt>E-mail</dt>
                  <dd>{registeredUser.email}</dd>
                </div>
                <div>
                  <dt>Телефон</dt>
                  <dd>{registeredUser.phone_number}</dd>
                </div>
                <div>
                  <dt>ИИН / Документ</dt>
                  <dd>{registeredUser.identification_number}</dd>
                </div>
              </dl>
              <div className="register-success__actions">
                <Link to="/" className="register-submit-btn register-success__home-link">
                  НА ГЛАВНУЮ
                </Link>
                <button
                  type="button"
                  className="register-reset-btn"
                  onClick={() => setRegisteredUser(null)}
                >
                  Зарегистрировать ещё
                </button>
              </div>
            </div>
          ) : (
            <form className="register-form" onSubmit={handleSubmit} noValidate>
              {FORM_FIELDS.map((field) => (
                <div key={field.id} className="register-field">
                  <label htmlFor={field.id} className="register-field__label">
                    {field.label}
                  </label>
                  <input
                    id={field.id}
                    name={field.id}
                    type={field.type}
                    autoComplete={field.autoComplete}
                    placeholder={field.placeholder}
                    value={formValues[field.id]}
                    onChange={handleInputChange}
                    className="register-field__input"
                    required
                  />
                </div>
              ))}

              {errorMessage && (
                <p className="register-error" role="alert">
                  {errorMessage}
                </p>
              )}

              <div className="register-form__submit-wrap">
                <button
                  type="submit"
                  className="register-submit-btn"
                  disabled={isSubmitting}
                >
                  {isSubmitting ? 'ОТПРАВКА...' : 'ЗАРЕГИСТРИРОВАТЬСЯ'}
                </button>
              </div>
            </form>
          )}
        </div>
      </section>

      <aside className="register-visual" aria-label="Счастливая семья">
        <img
          src={registerFamilyPhoto}
          alt="Отец поднимает малыша на руки, мама улыбается рядом"
          className="register-visual__image"
        />
      </aside>
    </div>
  );
}
