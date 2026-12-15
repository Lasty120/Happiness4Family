import { Link } from 'react-router-dom';
import { BrandLogo } from './BrandLogo';
import './Header.css';

/**
 * Renders the top navigation bar matching the landing page mockup.
 *
 * @param {{selectedCount: number, onOpenPreview: (section: string) => void}} props - Header state and section preview callback.
 * @returns {JSX.Element} Top navigation header component.
 */
export function Header({ selectedCount, onOpenPreview }) {
  return (
    <header className="site-header">
      <div className="site-header__inner">
        <BrandLogo size="md" />

        <nav className="site-nav" aria-label="Основная навигация">
          <button
            type="button"
            className="site-nav__item site-nav__button"
            onClick={() => onOpenPreview('selected')}
          >
            <span>Выбрано</span>
            <span className="site-nav__badge" aria-label={`Выбрано услуг: ${selectedCount}`}>
              {selectedCount}
            </span>
          </button>

          <button
            type="button"
            className="site-nav__item site-nav__item--active site-nav__button"
            onClick={() => onOpenPreview('services')}
          >
            Услуги
          </button>

          <button
            type="button"
            className="site-nav__item site-nav__button"
            onClick={() => onOpenPreview('resources')}
          >
            Ресурсы
          </button>

          <Link to="/register" className="site-nav__item">
            Личный кабинет
          </Link>
        </nav>
      </div>
    </header>
  );
}
