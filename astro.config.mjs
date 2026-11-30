import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
import tailwind from '@astrojs/tailwind';

// https://astro.build/config
// El sitio se sirve desde la raíz del dominio propio (https://rnmu.org), por eso
// no se define `base`: import.meta.env.BASE_URL resuelve a '/'.
// El dominio para GitHub Pages está en public/CNAME.
export default defineConfig({
  site: process.env.ASTRO_SITE || 'https://rnmu.org',
  integrations: [
    react(),
    tailwind({
      applyBaseStyles: false,
    }),
  ],
});
