/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        floresta: '#174C3C',
        esmeralda: '#24A36D',
        claro: '#DCEFE5',
        natural: '#F8FAF8',
        grafite: '#18221F',
        cinza: '#64748B',
        alerta: '#EAB308',
        perigo: '#DC2626',
      },
      fontFamily: { sans: ['Inter', 'system-ui', 'sans-serif'] },
    },
  },
  plugins: [],
}
