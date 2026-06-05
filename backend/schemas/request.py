from pydantic import BaseModel, Field, ConfigDict, field_validator


class MatchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    job_description: str = Field(..., description="Full job description text (min 20 chars)")
    top_k: int = Field(10, gt=0, le=30, description="Number of top candidates to return")

    @field_validator("job_description", mode="before")
    @classmethod
    def _strip_job_description(cls, v: str) -> str:
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator("job_description")
    @classmethod
    def _validate_min_length(cls, v: str) -> str:
        if not isinstance(v, str) or len(v) < 20:
            raise ValueError("job_description must be at least 20 characters long")
        return v

    @property
    def jd_text(self) -> str:
        return self.job_description
