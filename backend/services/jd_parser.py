import json
import os
import re

from loguru import logger

from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from schemas.response import JDStructured


class GeminiError(Exception):
    """Raised when Gemini / Google GenAI fails."""


PROMPT_TEMPLATE = """
Extract the following JSON object exactly (no surrounding text) from the job description.

Return a JSON object with the keys:
role (string),
skills (array of strings),
experience_min (integer),
experience_max (integer),
location (string).

Example output:

{{
  "role": "Generative AI Engineer",
  "skills": ["Python", "FastAPI", "LangChain"],
  "experience_min": 0,
  "experience_max": 2,
  "location": "Delhi NCR"
}}

Job Description:
{jd}
"""


def _strip_markdown_fences(text: str) -> str:
    text = text.strip()

    if text.startswith("```"):
        text = re.sub(
            r"^```(?:json)?\s*",
            "",
            text,
            flags=re.IGNORECASE,
        )

        text = re.sub(
            r"\s*```$",
            "",
            text,
            flags=re.IGNORECASE,
        )

    return text.strip()


async def parse_job_description(jd_text: str) -> JDStructured:

    jd = jd_text.strip()

    if not jd:
        raise ValueError("Empty job description")

    api_key = os.getenv("GOOGLE_API_KEY")
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    if not api_key:
        raise GeminiError("GOOGLE_API_KEY not configured")

    try:

        prompt = PromptTemplate(
            input_variables=["jd"],
            template=PROMPT_TEMPLATE,
        )

        prompt_text = prompt.format(jd=jd)

        llm = ChatGoogleGenerativeAI(
            google_api_key=api_key,
            model=model,
            temperature=0,
        )

        response = await llm.ainvoke(prompt_text)

        raw_text = (
            response.content
            if response and hasattr(response, "content")
            else ""
        )

        cleaned_text = _strip_markdown_fences(raw_text)

        if not cleaned_text.startswith("{"):
            start = cleaned_text.find("{")
            end = cleaned_text.rfind("}")

            if start == -1 or end == -1:
                raise GeminiError(
                    f"Gemini returned invalid JSON:\n{cleaned_text}"
                )

            cleaned_text = cleaned_text[start:end + 1]

        parsed = json.loads(cleaned_text)

        return JDStructured(
            role=str(parsed.get("role", "")).strip(),
            skills=[
                str(skill).strip()
                for skill in parsed.get("skills", [])
            ],
            experience_min=int(
                parsed.get("experience_min", 0)
            ),
            experience_max=int(
                parsed.get("experience_max", 50)
            ),
            location=str(
                parsed.get("location", "")
            ).strip(),
        )

    except Exception as e:
        logger.exception("Gemini extraction failed")
        raise GeminiError(str(e))