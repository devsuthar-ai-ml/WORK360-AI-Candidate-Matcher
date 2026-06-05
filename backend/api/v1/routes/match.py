from time import perf_counter
from typing import List

from fastapi import APIRouter, HTTPException
from loguru import logger

from schemas.request import MatchRequest
from schemas.response import MatchResponse, CandidateMatch
from services.jd_parser import parse_job_description, GeminiError
from services.search import hybrid_search
from services.ranking import score_candidates

router = APIRouter()


@router.post("/mike/match", response_model=MatchResponse)
async def match_endpoint(payload: MatchRequest):
    start = perf_counter()
    logger.info("Request received: parsing JD")

    try:
        jd_struct = await parse_job_description(payload.jd_text)
    except GeminiError as e:
        logger.error("Gemini failure: {}", e)
        raise HTTPException(status_code=503, detail="JD parsing (Gemini) failed")
    except Exception as e:
        logger.exception("JD extraction failed")
        raise HTTPException(status_code=500, detail="JD parsing failed")

    try:
        raw_candidates = await hybrid_search(jd_struct, top_k=30)
    except Exception as e:
        logger.exception("Candidate search failed")
        raise HTTPException(status_code=500, detail="Candidate search failed")

    if not raw_candidates:
        raise HTTPException(status_code=404, detail="No matching candidates found")

    scored = score_candidates(raw_candidates, jd_struct)
    top_matches: List[CandidateMatch] = [CandidateMatch(**candidate) for candidate in scored[: payload.top_k]]

    processing_time = f"{(perf_counter() - start):.3f}s"
    response = MatchResponse(
        status="success",
        processing_time=processing_time,
        candidates_evaluated=len(raw_candidates),
        jd_summary=jd_struct,
        matches=top_matches,
    )

    logger.info("Match completed: {} candidates evaluated, {} returned", len(raw_candidates), len(top_matches))
    return response
