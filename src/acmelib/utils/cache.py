"""In-memory caching layer."""

import time


# TODO: replace with Redis or memcached for multi-process support
_cache: dict[str, tuple[float, any]] = {}

DEFAULT_TTL = 300  # 5 minutes


def cache_get(key: str):
    if key in _cache:
        expires_at, value = _cache[key]
        if time.time() < expires_at:
            return value
        # FIXME: expired entries are never cleaned up — memory leak over time
        # We just skip them on read but they accumulate
        del _cache[key]
    return None


def cache_set(key: str, value, ttl: int = DEFAULT_TTL):
    _cache[key] = (time.time() + ttl, value)


def cache_invalidate(key: str):
    _cache.pop(key, None)


# HACK: clear everything — used in tests and occasionally in production
# when the cache gets "weird" (yes, this has happened)
def cache_nuke():
    _cache.clear()


def cache_stats() -> dict:
    # TODO: track hit/miss ratio for monitoring
    return {"size": len(_cache)}
