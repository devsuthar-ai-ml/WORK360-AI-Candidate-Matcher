from typing import List, Dict, Any

from loguru import logger
from pgvector import Vector

from database.database_client import get_db
from services.embeddings import EmbeddingGenerator, get_embedding_generator
from schemas.response import JDStructured

SEARCH_LIMIT = 30


async def hybrid_search(jd: JDStructured, top_k: int = 10) -> List[Dict[str, Any]]:
    """
    Perform hybrid search:
    - Apply SQL filters on experience range and location
    - Use pgvector cosine distance inside PostgreSQL
    - Return the top 30 candidates for ranking
    """

    db = get_db()

    embed_gen: EmbeddingGenerator = get_embedding_generator()

    query_text = f"{jd.role}. Skills: {', '.join(jd.skills)}"

    query_vector = Vector(
        embed_gen.embed_text(query_text)
    )

    sql = """
    SELECT
      id,
      full_name,
      email,
      role,
      skills,
      experience_years,
      location,
      resume_text,
      embedding <=> $3 AS cosine_distance
    FROM candidates
    WHERE experience_years >= $1
      AND experience_years <= $2
      AND embedding IS NOT NULL
    """

    params: List[Any] = [
        jd.experience_min,
        jd.experience_max,
        query_vector
    ]

    if jd.location:
        sql += """
        AND (
            lower(location) = lower($4)
            OR lower(location) = 'remote'
        )
        """
        params.append(jd.location)

    limit_placeholder = "$5" if jd.location else "$4"

    sql += f"""
    ORDER BY embedding <=> $3
    LIMIT {limit_placeholder}
    """

    params.append(SEARCH_LIMIT)

    logger.info("Running SQL hybrid vector search")

    records = await db.fetch(sql, *params)

    candidates: List[Dict[str, Any]] = []

    for record in records:

        cosine_distance = float(
            record["cosine_distance"] or 1.0
        )

        semantic_score = max(
            min(
                (1.0 - cosine_distance) * 100.0,
                100.0
            ),
            0.0
        )

        candidates.append(
            {
                "id": record["id"],
                "name": record["full_name"],   # FIXED
                "email": record["email"],
                "role": record["role"],
                "skills": record["skills"] or [],
                "experience_years": record["experience_years"],
                "location": record["location"],
                "resume_text": record["resume_text"],
                "semantic_score": semantic_score,
            }
        )

    logger.info(
        "Vector search returned {} candidates",
        len(candidates)
    )

    return candidates