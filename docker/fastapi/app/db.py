# db.py

import asyncpg
import os
from fastapi import HTTPException
import asyncio

POSTGRES_USER = os.getenv('POSTGRES_USER', 'admin')
POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'admin')
POSTGRES_DB = os.getenv('POSTGRES_DB', 'login_db')
POSTGRES_HOST = os.getenv('DB_HOST', 'primary_db')
POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5432')

# Connection pool cache
_db_pool = None

async def get_db_pool():
    global _db_pool
    if _db_pool is None:
        try:
            _db_pool = await asyncpg.create_pool(
                user=POSTGRES_USER,
                password=POSTGRES_PASSWORD,
                database=POSTGRES_DB,
                host=POSTGRES_HOST,
                port=POSTGRES_PORT
            )
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Database connection error: {str(e)}")
    return _db_pool

async def get_user(username: str):
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        result = await conn.fetchrow("SELECT * FROM users WHERE username = $1", username)
        return dict(result) if result else None
