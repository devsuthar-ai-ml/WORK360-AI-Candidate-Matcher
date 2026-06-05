import asyncio
from datetime import datetime
from typing import List

import asyncpg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = __import__("os").environ.get("DATABASE_URL")

CANDIDATES = [
    {
        "name": "Ananya Verma",
        "email": "ananya.verma@example.com",
        "role": "Generative AI Engineer",
        "skills": ["Python", "FastAPI", "LangChain", "NLP"],
        "experience_years": 2.0,
        "location": "Delhi",
        "resume_text": "Built language understanding pipelines with Python and LangChain for AI research support in a fast-paced startup.",
    },
    {
        "name": "Rohan Singh",
        "email": "rohan.singh@example.com",
        "role": "ML Engineer",
        "skills": ["Python", "TensorFlow", "PyTorch", "MLOps"],
        "experience_years": 4.5,
        "location": "Bangalore",
        "resume_text": "Developed production ML models and MLOps pipelines for recommendation systems using PyTorch and Kubernetes.",
    },
    {
        "name": "Priya Nair",
        "email": "priya.nair@example.com",
        "role": "AI Developer",
        "skills": ["Python", "Django", "Docker", "SQL"],
        "experience_years": 3.0,
        "location": "Hyderabad",
        "resume_text": "Created REST APIs with Django and Docker, integrating AI tools and database-driven workflows for enterprise clients.",
    },
    {
        "name": "Aditya Patel",
        "email": "aditya.patel@example.com",
        "role": "NLP Engineer",
        "skills": ["Python", "NLP", "TensorFlow", "SQL"],
        "experience_years": 5.0,
        "location": "Mumbai",
        "resume_text": "Led NLP feature engineering for chatbots and semantic search products using TensorFlow and PostgreSQL.",
    },
    {
        "name": "Sneha Kapoor",
        "email": "sneha.kapoor@example.com",
        "role": "GenAI Engineer",
        "skills": ["Python", "LangChain", "Gemini", "RAG"],
        "experience_years": 1.5,
        "location": "Remote",
        "resume_text": "Built generative pipelines with LangChain and Gemini models for secure document retrieval and summarization.",
    },
    {
        "name": "Karan Mehta",
        "email": "karan.mehta@example.com",
        "role": "Software Engineer",
        "skills": ["React", "Next.js", "SQL", "Docker"],
        "experience_years": 3.5,
        "location": "Faridabad",
        "resume_text": "Implemented scalable front-end applications with Next.js and integrated backend services with SQL databases.",
    },
    {
        "name": "Isha Sharma",
        "email": "isha.sharma@example.com",
        "role": "Data Scientist",
        "skills": ["Python", "SQL", "TensorFlow", "MLOps"],
        "experience_years": 4.0,
        "location": "Delhi NCR",
        "resume_text": "Delivered predictive analytics and MLOps workflows for customer segmentation, using TensorFlow and automation scripts.",
    },
    {
        "name": "Rahul Desai",
        "email": "rahul.desai@example.com",
        "role": "Backend Developer",
        "skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
        "experience_years": 2.5,
        "location": "Bangalore",
        "resume_text": "Built fault-tolerant APIs with FastAPI and PostgreSQL, optimizing database access and service stability.",
    },
    {
        "name": "Meera Joshi",
        "email": "meera.joshi@example.com",
        "role": "AI Research Engineer",
        "skills": ["Python", "PyTorch", "NLP", "RAG"],
        "experience_years": 6.0,
        "location": "Mumbai",
        "resume_text": "Published AI prototypes using PyTorch and retrieval-augmented generation for enterprise search applications.",
    },
    {
        "name": "Vikram Rao",
        "email": "vikram.rao@example.com",
        "role": "Full Stack Engineer",
        "skills": ["React", "Next.js", "FastAPI", "Docker"],
        "experience_years": 3.0,
        "location": "Remote",
        "resume_text": "Delivered end-to-end web applications combining Next.js UI with FastAPI backends and Docker deployment.",
    },
    {
        "name": "Alisha Jain",
        "email": "alisha.jain@example.com",
        "role": "ML Ops Engineer",
        "skills": ["Python", "MLOps", "Docker", "SQL"],
        "experience_years": 4.8,
        "location": "Hyderabad",
        "resume_text": "Managed model deployment and monitoring pipelines with Docker, SQL tracking, and automated CI/CD flows.",
    },
    {
        "name": "Nikhil Gupta",
        "email": "nikhil.gupta@example.com",
        "role": "AI Developer",
        "skills": ["Python", "LangChain", "React", "Supabase"],
        "experience_years": 2.2,
        "location": "Delhi",
        "resume_text": "Built AI-augmented interfaces using LangChain and Supabase, integrating conversational experiences with web UI.",
    },
    {
        "name": "Simran Kaur",
        "email": "simran.kaur@example.com",
        "role": "Data Engineer",
        "skills": ["Python", "SQL", "PostgreSQL", "Docker"],
        "experience_years": 3.3,
        "location": "Faridabad",
        "resume_text": "Designed data pipelines and ETL processes for reporting systems using PostgreSQL and container-based tooling.",
    },
    {
        "name": "Abhishek Nanda",
        "email": "abhishek.nanda@example.com",
        "role": "Software Developer",
        "skills": ["Python", "Django", "Docker", "SQL"],
        "experience_years": 5.5,
        "location": "Mumbai",
        "resume_text": "Created enterprise-grade Django applications with database-driven workflows and containerized deployment.",
    },
    {
        "name": "Shruti Sinha",
        "email": "shruti.sinha@example.com",
        "role": "AI Engineer",
        "skills": ["Python", "FastAPI", "Gemini", "NLP"],
        "experience_years": 1.8,
        "location": "Delhi NCR",
        "resume_text": "Built AI APIs and natural language workflows using FastAPI, Gemini, and structured retrieval methods.",
    },
]


INSERT_SQL = """
INSERT INTO candidates (full_name, email, role, skills, experience_years, location, resume_text, created_at, updated_at)
VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $8)
ON CONFLICT (email)
DO UPDATE SET
    full_name = excluded.full_name,
    role = excluded.role,
    skills = excluded.skills,
    experience_years = excluded.experience_years,
    location = excluded.location,
    resume_text = excluded.resume_text,
    updated_at = excluded.updated_at;
"""


async def seed_candidates() -> None:
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured")

    conn = await asyncpg.connect(DATABASE_URL)
    try:
        timestamp = datetime.utcnow()
        for candidate in CANDIDATES:
            await conn.execute(
                INSERT_SQL,
                candidate["name"],
                candidate["email"],
                candidate["role"],
                candidate["skills"],
                candidate["experience_years"],
                candidate["location"],
                candidate["resume_text"],
                timestamp,
            )
        print(f"Seeded {len(CANDIDATES)} candidates")
    finally:
        await conn.close()


if __name__ == "__main__":
    asyncio.run(seed_candidates())
