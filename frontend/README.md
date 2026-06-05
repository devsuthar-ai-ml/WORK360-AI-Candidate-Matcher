# WORK360 Candidate Matcher Frontend

A modern React + Vite + Tailwind frontend for the WORK360 recruitment dashboard.

## Setup

1. Open a terminal in `frontend`.
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the development server:
   ```bash
   npm run dev
   ```

## Backend Integration

The frontend expects a backend endpoint at:

- `POST http://127.0.0.1:8000/mike/match`

The request body:

```json
{
  "job_description": "string",
  "top_k": 3
}
```

## Notes

- Uses `VITE_API_BASE_URL` for backend configuration.
- Built for enterprise SaaS screening and recruiter workflows.
- Responsive mobile layout and dark theme included.
