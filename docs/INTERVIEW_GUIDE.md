# WORK360 Candidate Matcher – Interview Guide

## Project Overview

WORK360 Candidate Matcher is an AI-powered recruitment platform that helps recruiters find the most relevant candidates from a candidate database.

The recruiter submits a job description, the system extracts structured information using Gemini, performs semantic similarity search using pgvector embeddings, applies a custom ranking algorithm, and returns the best matching candidates with explainable scores.

---

# Architecture

The project follows a layered architecture.

### API Layer

Location:

```text
backend/api/v1/routes
```

Responsibilities:

* Receive requests
* Validate inputs
* Call business services
* Return responses

Files:

```text
health.py
match.py
```

---

### Service Layer

Location:

```text
backend/services
```

Responsibilities:

* JD Parsing
* Embedding Generation
* Semantic Search
* Candidate Ranking

Files:

```text
jd_parser.py
embeddings.py
search.py
ranking.py
```

---

### Database Layer

Location:

```text
backend/database
```

Responsibilities:

* PostgreSQL connection management
* Connection pooling
* Query execution

Files:

```text
database_client.py
```

---

### Schema Layer

Location:

```text
backend/schemas
```

Responsibilities:

* Request validation
* Response validation
* Data consistency

Files:

```text
request.py
response.py
```

---

### Frontend Layer

Location:

```text
frontend/src
```

Responsibilities:

* Recruiter interface
* JD submission
* Candidate display
* Score visualization

---

# Complete Data Flow

### Step 1

Recruiter pastes Job Description.

Example:

```text
Looking for AI Engineer with Python, FastAPI, LangChain and 2-4 years experience in Delhi NCR.
```

---

### Step 2

Frontend sends request:

```http
POST /mike/match
```

Request:

```json
{
  "job_description": "...",
  "top_k": 10
}
```

---

### Step 3

Gemini parses the JD.

Output:

```json
{
  "role": "AI Engineer",
  "skills": [
    "Python",
    "FastAPI",
    "LangChain"
  ],
  "experience_min": 2,
  "experience_max": 4,
  "location": "Delhi NCR"
}
```

---

### Step 4

Embedding is generated from:

```text
Role + Skills
```

Example:

```text
AI Engineer.
Skills: Python, FastAPI, LangChain
```

---

### Step 5

PostgreSQL applies filters:

```text
Experience
Location
```

---

### Step 6

pgvector performs semantic similarity search.

Similarity Metric:

```text
Cosine Distance
```

---

### Step 7

Top candidates are returned.

---

### Step 8

Ranking engine calculates:

* Semantic Score
* Skill Score
* Experience Score
* Location Score

---

### Step 9

Final Score is calculated.

---

### Step 10

Top candidates are returned to the recruiter.

---

# Database Design

Table:

```sql
candidates
```

Columns:

```text
id
full_name
email
role
skills
experience_years
location
resume_text
embedding
created_at
updated_at
```

---

# Why Gemini?

Gemini is used for job description understanding.

Benefits:

* Extracts role
* Extracts skills
* Extracts experience range
* Extracts location
* Converts unstructured text into structured JSON

Model:

```text
gemini-2.5-flash
```

Temperature:

```text
0
```

Reason:

To reduce randomness and get consistent output.

---

# Why LangChain?

Used for:

```text
PromptTemplate
ChatGoogleGenerativeAI
```

Benefits:

* Cleaner prompts
* Better maintainability
* Easier LLM integration

---

# Why PostgreSQL?

Benefits:

* Reliable
* Scalable
* Open-source
* Supports pgvector

---

# Why pgvector?

pgvector allows embeddings to be stored directly inside PostgreSQL.

Benefits:

* No separate vector database
* Fast similarity search
* Simple architecture

---

# Why all-MiniLM-L6-v2?

Embedding Model:

```text
sentence-transformers/all-MiniLM-L6-v2
```

Benefits:

* Lightweight
* Fast
* Accurate
* Free
* Generates 384-dimensional vectors

---

# Hybrid Search Strategy

WORK360 uses:

```text
Structured Filtering
+
Semantic Vector Search
```

Filters:

```text
Experience
Location
```

Then:

```text
Cosine Similarity Search
```

Benefits:

* Faster search
* Better precision
* Better relevance

---

# Ranking Formula

Final Score:

```text
Semantic Score   = 50%
Skill Score      = 30%
Experience Score = 10%
Location Score   = 10%
```

Formula:

```text
Final Score =
0.50 × Semantic
+
0.30 × Skill
+
0.10 × Experience
+
0.10 × Location
```

---

# Skill Score Calculation

Example:

Required Skills:

```text
Python
FastAPI
Docker
```

Candidate Skills:

```text
Python
FastAPI
SQL
```

Matched:

```text
Python
FastAPI
```

Score:

```text
2 / 3 × 100

66.67%
```

---

# Experience Score

Within range:

```text
100%
```

Outside range:

```text
10-point penalty per year difference
```

---

# Location Score

Exact Match:

```text
100
```

Remote Compatible:

```text
80
```

Mismatch:

```text
30
```

---

# Confidence Levels

```text
85+     High

65-84   Medium

Below 65 Low
```

---

# Edge Cases Handled

### Empty JD

Rejected

### Very Short JD

Validation Error

### Gemini Failure

503 Error

### No Candidate Found

404 Error

### Invalid JSON from Gemini

Handled through sanitization

### Markdown Code Blocks

Automatically removed

---

# Challenges Faced During Development

### Database URL Issues

Fixed environment configuration.

### pgvector Dimension Mismatch

Database vector dimension:

```text
1536
```

Model dimension:

```text
384
```

Fixed by updating schema to:

```text
vector(384)
```

### Candidate ID Type Issue

UUID and integer mismatch fixed.

### LangChain Import Issue

Updated imports to latest package structure.

### Smart App Control Blocking DLLs

Disabled Smart App Control to allow Python libraries.

---

# Future Improvements

* Resume PDF Upload
* Automatic Resume Parsing
* Authentication & Recruiter Accounts
* Candidate Management Dashboard
* Feedback-Based Ranking
* Analytics & Reporting
* Background Embedding Jobs
* Large-Scale Candidate Database
* Resume Version Tracking

---

# Common Interview Questions

### What problem does this project solve?

It automates candidate shortlisting by combining AI-based JD understanding with semantic candidate matching.

---

### Why use embeddings?

Embeddings capture meaning rather than exact keywords, improving matching quality.

---

### Why not use only SQL search?

SQL relies on exact text matching, while embeddings understand semantic similarity.

---

### Why keep ranking separate from search?

It separates retrieval logic from business logic and keeps the system modular.

---

### What would you improve in production?

Authentication, monitoring, analytics, resume ingestion pipelines, and scalable embedding generation.

---

# GitHub Repository

https://github.com/devsuthar-ai-ml/WORK360-AI-Candidate-Matcher
