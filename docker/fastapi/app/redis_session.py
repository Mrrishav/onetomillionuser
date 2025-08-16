import redis.asyncio as redis

REDIS_URL = "redis://redis:6379"

def get_redis():
    return redis.Redis.from_url(REDIS_URL, decode_responses=True)

async def store_token(username: str, token: str, expire_minutes: int):
    r = get_redis()
    await r.set(f"session:{username}", token, ex=expire_minutes * 60)

async def get_token(username: str):
    r = get_redis()
    return await r.get(f"session:{username}")

async def delete_token(username: str):
    r = get_redis()
    await r.delete(f"session:{username}")
