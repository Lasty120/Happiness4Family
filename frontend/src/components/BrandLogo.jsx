import { Link } from 'react-router-dom';

/**
 * Renders the stacked two-line Happiness 4 Family brand wordmark.
 *
 * @param {{size?: 'md' | 'lg'}} props - Optional sizing variant for header vs auth split layout.
 * @returns {JSX.Element} Clickable brand mark linking to the home page.
 */
export function BrandLogo({ size = 'md' }) {
  const fontSize = size === 'lg' ? 'clamp(2rem, 3.2vw, 2.75rem)' : 'clamp(1.5rem, 2.3vw, 2rem)';

  return (
    <Link
      to="/"
      style={{
        display: 'inline-flex',
        flexDirection: 'column',
        color: 'var(--green-primary)',
        fontWeight: 800,
        fontSize,
        lineHeight: 1.05,
        letterSpacing: '-0.02em',
      }}
      aria-label="Happiness 4 Family — на главную"
    >
      <span>Happiness 4</span>
      <span>Family</span>
    </Link>
  );
}
