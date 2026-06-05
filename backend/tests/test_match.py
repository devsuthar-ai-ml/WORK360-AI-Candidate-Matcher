import pytest
import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from httpx import AsyncClient
from schemas.response import JDStructured
import api.v1.routes.match as match_route


@pytest.mark.asyncio
async def test_valid_job_description_returns_200(monkeypatch, client: AsyncClient):
    async def fake_parse_job_description(jd_text: str) -> JDStructured:
        return JDStructured(
            role="Generative AI Engineer",
            skills=["Python", "FastAPI", "LangChain"],
            experience_min=0,
            experience_max=2,
            location="Delhi NCR",
        )

    async def fake_hybrid_search(jd_struct, top_k=30):
        return [
            {
                "id": "11111111-1111-1111-1111-111111111111",
                "name": "Test Candidate",
                "email": "test.candidate@example.com",
                "role": "Generative AI Engineer",
                "skills": ["Python", "FastAPI"],
                "experience_years": 1.5,
                "location": "Delhi NCR",
                "resume_text": "Experienced generative AI engineer.",
                "semantic_score": 95.0,
            }
        ]

    def fake_score_candidates(candidates, jd):
        candidate = candidates[0].copy()
        candidate.update(
            {
                "skill_score": 66.67,
                "experience_score": 100.0,
                "location_score": 100.0,
                "final_score": 93.33,
                "matched_skills": ["Python", "FastAPI"],
                "missing_skills": ["LangChain"],
                "confidence": "High",
                "rationale": "Matched skills: Python, FastAPI. Experience fits the requested range. Exact location match with JD location 'Delhi NCR'. Semantic relevance is 95.0.",
            }
        )
        return [candidate]

    monkeypatch.setattr(match_route, "parse_job_description", fake_parse_job_description)
    monkeypatch.setattr(match_route, "hybrid_search", fake_hybrid_search)
    monkeypatch.setattr(match_route, "score_candidates", fake_score_candidates)

    response = await client.post(
        "/mike/match",
        json={
            "job_description": "Need Generative AI Engineer with Python, FastAPI and LangChain skills. Location Delhi NCR. Experience 0-2 years.",
            "top_k": 1,
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "success"
    assert payload["candidates_evaluated"] == 1
    assert len(payload["matches"]) == 1
    assert payload["matches"][0]["confidence"] == "High"


@pytest.mark.asyncio
async def test_empty_job_description_returns_422(client: AsyncClient):
    response = await client.post(
        "/mike/match",
        json={
            "job_description": "Too short",
            "top_k": 1,
        },
    )

    assert response.status_code == 422
    payload = response.json()
    assert payload["detail"]
