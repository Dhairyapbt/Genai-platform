import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

def save_turn(session_id: str, role: str, content: str):
    redis_client.rpush(
        f"chat:{session_id}",
        json.dumps({"role": role, "content": content})
    )

def load_history(session_id: str, limit: int = 6):
    messages = redis_client.lrange(f"chat:{session_id}", -limit, -1)
    return [json.loads(m) for m in messages]
