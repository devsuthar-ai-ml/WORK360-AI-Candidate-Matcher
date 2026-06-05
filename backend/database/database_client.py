import os
from typing import Optional, List

import asyncpg
from dotenv import load_dotenv
from pgvector.asyncpg import register_vector

from loguru import logger

# Load .env file
load_dotenv()


class Database:
    def __init__(self, database_url: Optional[str] = None):
        self.database_url = database_url or os.getenv("DATABASE_URL")
        self.pool: Optional[asyncpg.Pool] = None

    async def init_pool(self) -> None:
        if not self.database_url:
            raise RuntimeError("DATABASE_URL is not set")

        logger.info("Initializing database connection pool")

        self.pool = await asyncpg.create_pool(
            dsn=self.database_url,
            init=self._register_vector,
            statement_cache_size=0
        )

    async def _register_vector(
        self,
        conn: asyncpg.Connection
    ) -> None:
        await register_vector(conn)

    async def close_pool(self) -> None:
        if self.pool:
            await self.pool.close()
            self.pool = None

    async def fetch(
        self,
        query: str,
        *args
    ) -> List[asyncpg.Record]:

        if not self.pool:
            raise RuntimeError(
                "Database pool has not been initialized"
            )

        async with self.pool.acquire() as conn:
            return await conn.fetch(query, *args)

    async def fetchrow(
        self,
        query: str,
        *args
    ) -> Optional[asyncpg.Record]:

        if not self.pool:
            raise RuntimeError(
                "Database pool has not been initialized"
            )

        async with self.pool.acquire() as conn:
            return await conn.fetchrow(query, *args)

    async def execute(
        self,
        query: str,
        *args
    ) -> str:

        if not self.pool:
            raise RuntimeError(
                "Database pool has not been initialized"
            )

        async with self.pool.acquire() as conn:
            return await conn.execute(query, *args)


_db: Optional[Database] = None


def get_db() -> Database:
    global _db

    if _db is None:
        _db = Database()

    return _db