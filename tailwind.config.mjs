/** @type {import('tailwindcss').Config} */

// Paleta institucional RNMU, derivada del logo (regla 60-30-10):
//  - 60 % base "galería": blanco galería, blanco puro y grises carbón.
//  - 30 % par institucional: vinotinto (primario) y azul académico (secundario).
//  - 10 % acentos del logo, solo para etiquetas, estados y categorías.
// Los tonos "-dark" de los acentos existen para texto sobre fondos suaves:
// el ocre (#C96D04) y el dorado (#D9A006) no alcanzan contraste AA como texto pequeño.
const rnmu = {
  // Marca institucional
  primary: '#7D0F21',          // Vinotinto RNMU
  'primary-dark': '#5C0A17',   // Vinotinto profundo (hover, footer, hero)
  'primary-light': '#F9EBEE',  // Rosa patrimonio
  secondary: '#00529B',        // Azul académico (enlaces, SIMCO)
  'secondary-dark': '#003D75', // Azul profundo (hover)
  'secondary-light': '#E8F1FA',
  // Neutros
  bg: '#FAF9F6',               // Blanco galería
  surface: '#FFFFFF',          // Blanco puro
  ink: '#22252A',              // Carbón editorial
  muted: '#525860',            // Gris pizarra
  border: '#E2E4E8',           // Gris piedra
  // Acentos y estados
  green: '#3E7D20',            // Historia natural: "Abierto"
  'green-dark': '#2D5C17',
  'green-soft': '#EDF6E8',
  ochre: '#C96D04',            // Arqueología: "Cita previa"
  'ochre-dark': '#8A4B03',
  'ochre-soft': '#FDF3E3',
  crimson: '#C62828',          // Átomo: "Cerrado" y errores
  'crimson-dark': '#A11F1F',
  'crimson-soft': '#FDECEC',
  gold: '#D9A006',             // Conocimiento: solo detalles decorativos
  'gold-soft': '#FEF9E7',
};

export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        rnmu,
        // Escalas "brand-*" recalculadas sobre la nueva paleta, para que los
        // matices intermedios que usan los componentes sigan siendo coherentes.
        brand: {
          burgundy: {
            50: '#F9EBEE',
            100: '#F2D3D9',
            200: '#E4AAB4',
            300: '#D07A8A',
            400: '#B34A5E',
            500: '#9A2638',
            600: '#8A1729',
            700: '#7D0F21',
            800: '#7D0F21',
            900: '#5C0A17',
            950: '#3D0710',
          },
          navy: {
            50: '#E8F1FA',
            100: '#D1E3F4',
            200: '#A6C8E8',
            300: '#6FA5D6',
            400: '#3A80C0',
            500: '#1567AE',
            600: '#00529B',
            700: '#00529B',
            800: '#003D75',
            900: '#002E58',
            950: '#001D38',
          },
          gold: {
            50: '#FEF9E7',
            100: '#FDF0C4',
            200: '#FBE28A',
            300: '#F5CD48',
            400: '#E8B71A',
            500: '#D9A006',
            600: '#B88504',
            700: '#8F6505',
            800: '#6E4E08',
            900: '#5A400B',
            950: '#332304',
          },
        },
        // Grises neutros "galería", anclados en Gris piedra (200), Gris pizarra (600)
        // y Carbón editorial (900). gray-500 o más oscuro cumple AA como texto.
        gray: {
          50: '#F4F5F7',
          100: '#ECEEF1',
          200: '#E2E4E8',
          300: '#CDD1D7',
          400: '#8C929A',
          500: '#656B73',
          600: '#525860',
          700: '#3E434A',
          800: '#2E3238',
          900: '#22252A',
          950: '#16181C',
        },
      },
      fontFamily: {
        // Pilas de fuentes nativas del sistema: cero descargas y cero envío de IPs a terceros.
        sans: ['ui-sans-serif', 'system-ui', '-apple-system', 'BlinkMacSystemFont', '"Segoe UI"', 'Roboto', '"Helvetica Neue"', 'Arial', '"Noto Sans"', 'sans-serif'],
        serif: ['ui-serif', 'Georgia', 'Cambria', '"Times New Roman"', 'Times', 'serif'],
      },
    },
  },
  plugins: [],
};
