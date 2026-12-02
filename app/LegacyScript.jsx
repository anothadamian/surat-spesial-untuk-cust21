'use client';

import { useEffect } from 'react';

export default function LegacyScript() {
  useEffect(() => {
    if (window.__evaBirthdayLegacyState) return;

    window.__evaBirthdayLegacyState = 'loading';
    const script = document.createElement('script');
    script.src = '/legacy.js?v=3';
    script.async = true;
    script.dataset.evaBirthdayLegacy = 'true';
    script.onload = () => {
      window.__evaBirthdayLegacyState = 'loaded';
    };
    script.onerror = () => {
      delete window.__evaBirthdayLegacyState;
    };
    document.body.appendChild(script);
  }, []);

  return <span data-legacy-loader hidden aria-hidden="true" />;
}
