import os # Use of environment variables
import json
import redis

# Create a single Redis client
def get_redis_client(): # Connecting python backend to the redis layer
    return redis.Redis(
        host=os.getenv("REDIS_HOST", "localhost"),
        port=int(os.getenv("REDIS_PORT", 6379)),
        decode_responses=True  # returns strings instead of bytes, redis returns bits by default
    )

r = get_redis_client()


# Generic SET cache
def set_cache(key, value, ttl=60):
    """
    Store any JSON-serializable value in Redis.
    ttl = time-to-live in seconds
    """
    try:
        serialized = json.dumps(value) # Converts python to string, redis works in strings not python objects
        r.set(key, serialized, ex=ttl)
    except Exception as e:
        print(f"[Redis SET error] {e}")


# Generic GET cache
def get_cache(key):
    """
    Retrieve cached value and deserialize JSON.
    Returns None if not found or error.
    """
    try:
        data = r.get(key)
        if data:
            return json.loads(data)
        return None
    except Exception as e:
        print(f"[Redis GET error] {e}")
        return None


# Delete cache (manual invalidation)
def delete_cache(key):
    try:
        r.delete(key)
    except Exception as e:
        print(f"[Redis DELETE error] {e}")


# Helper to build dynamic keys
def make_cache_key(prefix, **kwargs):
    """
    Example:
    make_cache_key("leaderboard", mode="global", limit=10) mode seperates different querries from the same larger dataset 
    → "leaderboard:mode=global:limit=10"
    """
    parts = [prefix]
    for k, v in kwargs.items():
        parts.append(f"{k}={v}")
    return ":".join(parts)