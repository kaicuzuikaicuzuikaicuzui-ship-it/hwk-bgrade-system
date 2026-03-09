/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        brand: { green: "#00ab33", dark: "#111827" }
      },
      animation: {
        "pulse-red": "pulse 1s cubic-bezier(0.4,0,0.6,1) infinite",
      }
    }
  },
  plugins: []
}
