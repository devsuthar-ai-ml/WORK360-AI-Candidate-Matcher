import asyncio
import os
from typing import List

import asyncpg
from dotenv import load_dotenv
from pgvector import Vector
from pgvector.asyncpg import register_vector
from sentence_transformers import SentenceTransformer

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)
BATCH_SIZE = int(os.getenv("EMBEDDING_BATCH_SIZE", "32"))


async def generate_embeddings() -> None:
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured")

    model = SentenceTransformer(MODEL_NAME)
    print(f"Loaded embedding model: {MODEL_NAME}")

    pool = await asyncpg.create_pool(
        dsn=DATABASE_URL,
        init=register_vector,
        statement_cache_size=0
    )

    try:
        async with pool.acquire() as conn:

            rows = await conn.fetch(
                """
                SELECT
                    id,
                    role,
                    skills,
                    resume_text
                FROM candidates
                WHERE embedding IS NULL
                """
            )

            if not rows:
                print("No candidates require embeddings.")
                return

            texts: List[str] = []
            ids = []

            for row in rows:
                text_parts = [
                    row["role"] or "",
                    ", ".join(row["skills"] or []),
                    row["resume_text"] or ""
                ]

                texts.append(
                    "\n".join(
                        filter(None, text_parts)
                    )
                )

                # IMPORTANT FIX
                ids.append(row["id"])

            for i in range(0, len(texts), BATCH_SIZE):

                batch_texts = texts[i:i + BATCH_SIZE]
                batch_ids = ids[i:i + BATCH_SIZE]

                print(
                    f"Embedding batch {i // BATCH_SIZE + 1}: "
                    f"{len(batch_texts)} candidates"
                )

                batch_vectors = model.encode(
                    batch_texts,
                    show_progress_bar=False
                )

                for candidate_id, vector in zip(
                    batch_ids,
                    batch_vectors
                ):

                    await conn.execute(
                        """
                        UPDATE candidates
                        SET
                            embedding = $1,
                            updated_at = NOW()
                        WHERE id = $2
                        """,
                        Vector(
                            vector.tolist()
                            if hasattr(vector, "tolist")
                            else list(vector)
                        ),
                        candidate_id
                    )

            print(
                f"Updated embeddings for {len(rows)} candidates"
            )

    finally:
        await pool.close()


if __name__ == "__main__":
    asyncio.run(generate_embeddings())