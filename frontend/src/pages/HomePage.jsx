import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { fetchHomeSummary } from '../api/usersApi';
import heroFamilyPhoto from '../assets/hero-family.jpg';
import { Header } from '../components/Header';
import './HomePage.css';

const PREVIEW_CONTENT = {
  services: {
    title: 'Каталог социальных и гуманитарных услуг',
    description:
      'В следующем этапе здесь появится мастер подбора льгот: ответьте на несколько вопросов о составе семьи, и сервис автоматически покажет доступные программы поддержки.',
  },
  selected: {
    title: 'Выбранные меры поддержки',
    description:
      'Ваша корзина помощи позволяет собрать необходимые заявки в одном месте и оформить их без очередей и сложных бланков.',
  },
  resources: {
    title: 'Полезные ресурсы и памятки',
    description:
      'Собрали проверенные документы, контакты социальных служб и пошаговые инструкции для многодетных семей и опекунов.',
  },
};

/**
 * Renders the primary Happiness 4 Family landing page matching the design mockup.
 *
 * @returns {JSX.Element} Home landing page component.
 */
export function HomePage() {
  const [selectedCount, setSelectedCount] = useState(1);
  const [servicesCount, setServicesCount] = useState(3);
  const [activeModalKey, setActiveModalKey] = useState(null);

  useEffect(() => {
    let isMounted = true;

    async function loadSummary() {
      try {
        const data = await fetchHomeSummary(1);
        if (isMounted && data) {
          setSelectedCount(data.selected_count);
          setServicesCount(data.available_services_count);
        }
      } catch {
        // Keep default fallback counts if backend server is offline during static preview.
      }
    }

    loadSummary();
    return () => {
      isMounted = false;
    };
  }, []);

  const modalInfo = activeModalKey ? PREVIEW_CONTENT[activeModalKey] : null;

  return (
    <div className="home-page">
      <Header
        selectedCount={selectedCount}
        onOpenPreview={(section) => setActiveModalKey(section)}
      />

      <main className="hero-section">
        <img
          src={heroFamilyPhoto}
          alt="Счастливая семья с воздушными шарами на природе"
          className="hero-section__image"
        />
        <div className="hero-section__overlay" aria-hidden="true" />

        <div className="hero-section__content">
          <h1 className="hero-section__title">
            ПОЛУЧИТЕ ЛЕГКУЮ
            <br />
            ПОМОЩЬ В ОДИН КЛИК
          </h1>

          <p className="hero-section__subtitle">
            Если вы многодетная семья, вы опекун в сложных жизненных обстоятельствах, или вы просто
            нуждаетесь в помощи и не знаете что вы можете получить.
          </p>

          <button
            type="button"
            className="hero-section__cta"
            onClick={() => setActiveModalKey('services')}
          >
            УЗНАТЬ ОБ УСЛУГАХ
          </button>
        </div>
      </main>

      <footer className="home-footer-strip" aria-hidden="true" />

      {modalInfo && (
        <div
          className="preview-modal-backdrop"
          role="dialog"
          aria-modal="true"
          aria-labelledby="preview-modal-title"
          onClick={() => setActiveModalKey(null)}
        >
          <div className="preview-modal" onClick={(event) => event.stopPropagation()}>
            <h2 id="preview-modal-title" className="preview-modal__title">
              {modalInfo.title}
            </h2>
            <p className="preview-modal__text">{modalInfo.description}</p>
            <p className="preview-modal__meta">
              Доступных программ в базе: <strong>{servicesCount}</strong>
            </p>
            <div className="preview-modal__actions">
              <Link to="/register" className="preview-modal__primary">
                Перейти к регистрации
              </Link>
              <button
                type="button"
                className="preview-modal__secondary"
                onClick={() => setActiveModalKey(null)}
              >
                Закрыть
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
