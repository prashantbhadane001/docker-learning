import json
import os
from contextlib import asynccontextmanager

import psycopg
import redis
from fastapi import FastAPI
from pydantic import BaseModel, Field

cache = redis.Redis(host=os.environ["REDIS_HOST"], decode_responses=True,
                    socket_connect_timeout=2, socket_timeout=2)
key = "practice:messages"

@asynccontextmanager
async def lifespan(app):
    with psycopg.connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS messages (id SERIAL PRIMARY KEY, body TEXT NOT NULL)")
    yield

app = FastAPI(lifespan=lifespan)

class Message(BaseModel):
    text: str = Field(min_length=1, max_length=500)

@app.post("/messages", status_code=201)
def save(message: Message):
    with psycopg.connect() as db:
        db.execute("INSERT INTO messages (body) VALUES (%s)", (message.text,))
    cache.delete(key)
    return {"saved": True}

@app.get("/messages")
def history():
    hit = cache.get(key)
    if hit is not None:
        return {"source": "Redis", "messages": json.loads(hit)}
    with psycopg.connect() as db:
        rows = db.execute("SELECT body FROM messages ORDER BY id").fetchall()
    items = [row[0] for row in rows]
    cache.set(key, json.dumps(items), ex=60)
    return {"source": "PostgreSQL", "messages": items}
