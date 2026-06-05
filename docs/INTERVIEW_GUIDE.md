# WORK360 Candidate Matcher Interview Guide

## 1. Architecture Explanation

WORK360 is built with a clean separation of concerns:

- **API layer**: FastAPI routes in `backend/api/v1/routes`.
- **Service layer**: JD parsing, search, ranking, and embedding logic in `backend/services`.
- **Database layer**: asyncpg pool management in `backend/database/database_client.py`.
- **Schema layer**: Pydantic models in `backend/schemas`.
- **Scripts**: seeding and embedding generation in `backend/scripts`.

## 2. Data Flow Explanation

1. Recruiter sends a job description to `/mike/match`.
2. The backend parses the JD using Gemini via `ChatGoogleGenerativeAI`.
3. Parsed fields are validated into a Pydantic `JDStructured` model.
4. The search service applies SQL filters for experience and location.
5. A pgvector vector search computes cosine distance inside PostgreSQL.
6. The top 30 candidate set is returned for ranking.
7. The ranking layer scores each candidate and adds explainability.
8. The API returns the final ranked candidates.

## 3. Why Gemini

- Gemini is used for natural language understanding of job descriptions.
- It enables deterministic structured output when prompted correctly.
- The model is used with `temperature=0` to reduce randomness.

## 4. Why LangChain

- LangChain provides prompt templating and guardrails.
- It simplifies the LLM invocation flow.
- The solution uses modern `ChatGoogleGenerativeAI` and `ainvoke()`.

## 5. Why pgvector

- pgvector stores embeddings natively in PostgreSQL.
- It allows efficient similarity search using index support.
- This avoids moving large vectors into application memory.

## 6. Why Hybrid Search

- SQL filters reduce the candidate set first using deterministic fields.
- Vector search then ranks candidates semantically.
- This balances precision and speed.

## 7. Why Scoring Engine

- Most candidates are semantically relevant, but not all match the JD exactly.
- The scoring engine adds skill, experience, and location factors.
- This creates explainable shortlisting results.

## 8. Why Supabase

- Supabase is a managed PostgreSQL platform with pgvector support.
- It matches the requirement for Postgres + modern vector search.
- The code is database-agnostic enough for any Postgres host.

## 9. Why FastAPI

- FastAPI is fast, async, and easy to explain.
- It integrates well with Pydantic for request/response validation.
- It supports lifecycle events for database connection pools.

## 10. Edge Cases Handled

- Empty or too-short job descriptions are rejected.
- Gemini integration failures return `503`.
- No matched candidates return `404`.
- SQL filtering keeps location and experience bounds strict.
- Markdown code fences are stripped from Gemini responses.

## 11. Future Improvements

- Add frontend UI with Next.js, Tailwind, and candidate detail cards.
- Add authorization and user sessions.
- Add model telemetry and prompt versioning.
- Add more robust JD schema enforcement.
- Add fallback search for poor embeddings.

## 12. Top 20 Technical Interview Questions and Answers

1. **How does the application parse job descriptions?**
   - It uses LangChain with `ChatGoogleGenerativeAI`, a structured prompt, and JSON validation.

2. **How is determinism enforced?**
   - The Gemini call uses `temperature=0` and a strict prompt asking for JSON only.

3. **Why do you use pgvector?**
   - To store and search embeddings directly in PostgreSQL, avoiding external vector stores.

4. **What is hybrid search?**
   - Filtering by SQL on deterministic fields, then applying vector similarity on the reduced set.

5. **Why filter on experience and location first?**
   - It cuts down candidates quickly and lets semantic search focus on role/skill similarity.

6. **How do you compute final score?**
   - Weighted sum: semantic 50%, skills 30%, experience 10%, location 10%.

7. **Why not use role as a SQL filter?**
   - Roles are semantically similar and should be matched via embeddings, not exact text.

8. **How are missing skills reported?**
   - The ranking code compares candidate skills to JD skills and returns missing values.

9. **What does the confidence label mean?**
   - `High` for final score >= 85, `Medium` for >= 65, otherwise `Low`.

10. **Why use asyncpg?**
    - It provides efficient async PostgreSQL access for FastAPI.

11. **How does the app manage DB connections?**
    - It initializes a shared asyncpg pool on startup and closes it on shutdown.

12. **What is `ChatGoogleGenerativeAI` used for?**
    - It calls the Gemini model from LangChain with async invocation.

13. **How do you handle bad Gemini outputs?**
    - The app strips Markdown fences, sanitizes JSON, and raises `GeminiError` if invalid.

14. **Why use Pydantic v2?**
    - It provides modern validation and field validators for request handling.

15. **What happens when no candidates are found?**
    - The API returns a 404 error with a clear message.

16. **How does the embedding script work?**
    - It loads `all-MiniLM-L6-v2`, batches candidate text, encodes vectors, and updates the DB.

17. **Why is the ranking layer separate from search?**
    - It keeps semantic search pure and lets business rules apply in a clear scoring layer.

18. **What would you improve for production?**
    - Add robust logging, observability, request tracing, and retry handling.

19. **How would you test this system?**
    - Use unit tests for parsing/search/ranking and API tests for endpoint behavior.

20. **How do you avoid secrets in code?**
    - All sensitive values are loaded from `.env` and never committed to source control.
