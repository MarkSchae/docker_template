# Core business logic

from utils.cache import get_cache, set_cache, make_cache_key
from db.queries import fetch_leaderboard_from_db

# Function to run when fetching global leaderboard
def get_leaderboard(mode="global", limit=10):

    key = make_cache_key("leaderboard", mode=mode, limit=limit)

    # 1. Try cache
    cached = get_cache(key)
    if cached:
        return {"source": "cache", "data": cached}

    # 2. DB fallback
    data = fetch_leaderboard_from_db(mode, limit)

    # 3. Cache result
    set_cache(key, data, ttl=30)

    return {"source": "db", "data": data}