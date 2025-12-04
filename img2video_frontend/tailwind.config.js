/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        bento: {
          bg: '#f5f5f7',
          card: 'rgba(255, 255, 255, 0.8)',
          'card-hover': 'rgba(255, 255, 255, 0.95)',
          border: 'rgba(0, 0, 0, 0.06)',
          'border-hover': 'rgba(0, 0, 0, 0.12)',
          text: '#1d1d1f',
          subtext: '#6e6e73',
          accent: '#0071e3',
          'accent-hover': '#0077ed',
          'accent-light': '#e8f2ff',
        }
      },
      fontFamily: {
        sans: ['SF Pro Display', '-apple-system', 'BlinkMacSystemFont', 'Inter', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        'bento': '24px',
        'bento-lg': '32px',
      },
      backdropBlur: {
        'bento': '20px',
      },
      boxShadow: {
        'bento': '0 4px 20px rgba(0, 0, 0, 0.08), 0 1px 3px rgba(0, 0, 0, 0.05)',
        'bento-hover': '0 8px 30px rgba(0, 0, 0, 0.12), 0 2px 6px rgba(0, 0, 0, 0.08)',
        'bento-lg': '0 10px 40px rgba(0, 0, 0, 0.1), 0 2px 8px rgba(0, 0, 0, 0.06)',
      }
    },
  },
  plugins: [],
}
