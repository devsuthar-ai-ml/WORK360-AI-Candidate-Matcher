from typing import Dict, Any, List

from schemas.response import JDStructured


def _compute_skill_score(candidate_skills: List[str], required_skills: List[str]) -> (float, List[str], List[str]):
    req_lower = [s.strip().lower() for s in required_skills]
    cand_lower = [s.strip().lower() for s in candidate_skills]
    matched = [s for s in candidate_skills if s.strip().lower() in req_lower]
    missing = [s for s in required_skills if s.strip().lower() not in cand_lower]
    score = 0.0
    if req_lower:
        score = len(matched) / len(req_lower) * 100.0
    return score, matched, missing


def _compute_experience_score(exp_years: float, min_exp: int, max_exp: int) -> float:
    if exp_years is None:
        return 0.0
    if min_exp <= exp_years <= max_exp:
        return 100.0
    if exp_years < min_exp:
        diff = min_exp - exp_years
    else:
        diff = exp_years - max_exp
    score = max(0.0, 100.0 - diff * 10.0)
    return score


def _compute_location_score(candidate_loc: str, jd_loc: str) -> float:
    if not candidate_loc:
        return 30.0
    cand = candidate_loc.strip().lower()
    jd = jd_loc.strip().lower()
    if cand == jd and jd:
        return 100.0
    if cand == "remote" or "remote" in jd:
        return 80.0
    return 30.0


def _location_rationale(candidate_loc: str, jd_loc: str) -> str:
    if not candidate_loc:
        return "Candidate location unavailable; assume low location fit."
    cand = candidate_loc.strip()
    jd = jd_loc.strip()
    if not jd:
        return f"Candidate located in {cand}; no JD location constraint provided."
    if cand.lower() == jd.lower():
        return f"Exact location match with JD location '{jd}'."
    if cand.lower() == "remote" or "remote" in jd.lower():
        return f"Remote candidate fits remote-friendly JD location."
    return f"Location '{cand}' differs from JD location '{jd}', but remote candidates may still be considered."


def score_candidates(candidates: List[Dict[str, Any]], jd: JDStructured) -> List[Dict[str, Any]]:
    results = []
    for candidate in candidates:
        skill_score, matched_skills, missing_skills = _compute_skill_score(candidate.get("skills", []), jd.skills)
        experience_years = candidate.get("experience_years")
        experience_score = _compute_experience_score(experience_years or 0.0, jd.experience_min, jd.experience_max)
        location_score = _compute_location_score(candidate.get("location") or "", jd.location or "")
        semantic_score = float(candidate.get("semantic_score", 0.0))

        final_score = (
            semantic_score * 0.50 + skill_score * 0.30 + experience_score * 0.10 + location_score * 0.10
        )

        if final_score >= 85:
            confidence = "High"
        elif final_score >= 65:
            confidence = "Medium"
        else:
            confidence = "Low"

        experience_note = (
            "Experience fits the requested range."
            if jd.experience_min <= (experience_years or 0.0) <= jd.experience_max
            else f"Candidate experience is {(experience_years or 0.0):.1f} years and falls outside the requested range."
        )

        skill_summary = (
            f"Matched skills: {', '.join(matched_skills)}."
            if matched_skills
            else "No requested skills were found in this candidate profile."
        )

        rationale = (
            f"{skill_summary} {experience_note} "
            f"{_location_rationale(candidate.get('location') or '', jd.location or '')} "
            f"Semantic relevance is {semantic_score:.1f}."
        ).strip()

        scored_candidate = dict(candidate)
        scored_candidate.update(
            {
                "skill_score": round(skill_score, 2),
                "experience_score": round(experience_score, 2),
                "location_score": round(location_score, 2),
                "final_score": round(final_score, 2),
                "matched_skills": matched_skills,
                "missing_skills": missing_skills,
                "confidence": confidence,
                "rationale": rationale,
            }
        )
        results.append(scored_candidate)

    results.sort(key=lambda x: x["final_score"], reverse=True)
    return results
