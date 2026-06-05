from __future__ import annotations

from typing import List, Optional, Literal

from pydantic import BaseModel, Field, ConfigDict


class JDStructured(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: str = Field(...)
    skills: List[str] = Field(default_factory=list)
    experience_min: int = Field(0)
    experience_max: int = Field(50)
    location: str = Field("")


class CandidateBase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: int
    name: str
    email: str
    role: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    experience_years: Optional[float] = None
    location: Optional[str] = None
    resume_text: Optional[str] = None


class CandidateMatch(CandidateBase):
    semantic_score: float = Field(..., ge=0.0, le=100.0)
    skill_score: float = Field(..., ge=0.0, le=100.0)
    experience_score: float = Field(..., ge=0.0, le=100.0)
    location_score: float = Field(..., ge=0.0, le=100.0)
    final_score: float = Field(..., ge=0.0, le=100.0)

    matched_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)

    confidence: Literal["High", "Medium", "Low"]
    rationale: str = Field(...)


class MatchResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["success", "error"]
    processing_time: str
    candidates_evaluated: int
    jd_summary: JDStructured
    matches: List[CandidateMatch] = Field(default_factory=list)