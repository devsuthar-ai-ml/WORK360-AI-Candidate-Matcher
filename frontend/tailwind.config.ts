import type { Config } from "tailwindcss";

export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        brand: {
          950: "#020617",
          900: "#081027",
          800: "#111b3f",
          700: "#1a2c5b",
          500: "#4f7cff"
        }
      },
      boxShadow: {
        soft: "0 20px 60px rgba(15, 23, 42, 0.35)"
      }
    }
  },
  plugins: []
} satisfies Config;
