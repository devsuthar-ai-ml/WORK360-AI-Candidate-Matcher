# WORK360 Candidate Matcher

A simple, production-ready MVP for shortlisting candidates from a PostgreSQL database using AI-powered job description understanding and semantic search.

## Project Overview

`WORK360 Candidate Matcher` helps recruiters convert job descriptions into structured hiring requirements, search candidate profiles with hybrid filtering and vector search, rank matches with explainable scoring, and return the best candidates for review.

## Architecture

```
Job Description --> API --> JD Parser (Gemini + LangChain)
                                |
                                v
                          Structured JD
                                |
               ----------------+----------------
               |                                 |
   SQL Filter (experience, location)       Vector Search (pgvector)
               |                                 |
               +--------- Hybrid search result --+
                                |
                          Scoring engine
                                |
                          Ranked matches
                                |
                      /api/mike/match response
```

### Layers

- `backend/api/v1/routes` — HTTP routes for health check and matching.
- `backend/services` — business logic for JD parsing, search, ranking, and embeddings.
- `backend/database` — async database pool and connection lifecycle.
- `backend/schemas` — Pydantic request/response models.
- `backend/scripts` — seed and embedding utilities.
- `backend/tests` — automated API tests.

## Folder Structure

- `backend/`
  - `api/v1/routes/` — FastAPI endpoints
  - `services/` — JD parsing, search, ranking
  - `database/` — asyncpg pool, migrations
  - `schemas/` — request/response models
  - `scripts/` — seed and embedding generator
  - `tests/` — pytest tests
  - `main.py` — FastAPI application entrypoint
- `docs/INTERVIEW_GUIDE.md` — architecture and interview notes
- `.env.example` — environment variable template

## Setup Instructions

1. Copy `.env.example` to `.env`.
2. Set your Supabase/Postgres credentials.
3. Add `GOOGLE_API_KEY` and `GEMINI_MODEL`.
4. Install dependencies in the backend:

```bash
cd C:\Users\Hp\Desktop\Work360\backend
python -m pip install -r requirements.txt
```

## Supabase / postgres Setup

1. Create a Supabase project or PostgreSQL database.
2. Ensure `pgvector` and `pgcrypto` extensions are enabled.
3. Run the migration:

```bash
psql "$DATABASE_URL" -f backend/database/migrations/0001_create_candidates.sql
```

4. Confirm the `candidates` table is created.

## Gemini Setup

1. Create a Google Cloud service account with the Generative AI API enabled.
2. Store the API key in `.env` as `GOOGLE_API_KEY`.
3. Set `GEMINI_MODEL=gemini-2.5-flash` or another supported Gemini model.

## Running the Backend

```bash
cd C:\Users\Hp\Desktop\Work360\backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Seed Data

```bash
cd C:\Users\Hp\Desktop\Work360\backend
python scripts/seed_candidates.py
```

## Embedding Generation

```bash
cd C:\Users\Hp\Desktop\Work360\backend
python scripts/generate_embeddings.py
```

## Example API Request

```bash
curl -X POST "http://localhost:8000/mike/match" \
  -H "Content-Type: application/json" \
  -d '{
    "job_description": "Need Generative AI Engineer with Python, FastAPI and LangChain skills. Location Delhi NCR. Experience 0-2 years.",
    "top_k": 10
  }'
```

## Example Response

```json
{
  "status": "success",
  "processing_time": "0.512s",
  "candidates_evaluated": 30,
  "jd_summary": {
    "role": "Generative AI Engineer",
    "skills": ["Python", "FastAPI", "LangChain"],
    "experience_min": 0,
    "experience_max": 2,
    "location": "Delhi NCR"
  },
  "matches": [
    {
      "id": "...",
      "name": "...",
      "email": "...",
      "role": "...",
      "skills": ["..."],
      "experience_years": 1.5,
      "location": "Delhi NCR",
      "resume_text": "...",
      "semantic_score": 92.4,
      "skill_score": 80.0,
      "experience_score": 100.0,
      "location_score": 100.0,
      "final_score": 90.7,
      "matched_skills": ["Python", "FastAPI"],
      "missing_skills": ["LangChain"],
      "confidence": "High",
      "rationale": "Matched skills: Python, FastAPI. Experience fits the requested range. Exact location match with JD location 'Delhi NCR'. Semantic relevance is 92.4."
    }
  ]
}
```

## Testing

```bash
cd C:\Users\Hp\Desktop\Work360\backend
pytest
```

## Future Improvements

- Add frontend components with Next.js and Tailwind.
- Add detailed candidate resume views.
- Store historical match sessions for recruiter review.
- Add more robust JD extraction prompts and schema validation.
- Add monitoring and logging for production readiness.
