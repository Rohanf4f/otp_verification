import redis as _redis

# Wrapper module to avoid shadowing the external `redis` package.
redis_client = _redis.Redis(host='127.0.0.1', port=6379, db=0, decode_responses=True)
