import os

from dotenv import load_dotenv
from sqlalchemy import create_engine,text
load_dotenv()

DB_CONNECTION_STRING=os.getenv("POSTGRES_CONNECTION_STRING")

def init_db():
    engine =  create_engine(url=DB_CONNECTION_STRING)
    with engine.begin() as conn:
        conn.execute(text("""
         CREATE TABLE IF NOT EXISTS chat_messages (
            id SERIAL PRIMARY KEY,
            role VARCHAR(16) NOT NULL CHECK (role IN ('user','assistant','system')),
            content TEXT NOT NULL,
            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
        );        
        """))

    return engine

db_engin = init_db()
print(f"DB initialized { db_engin.name }...")

def fetch_db_messages(limit:int=10):
    with db_engin.begin() as conn:
        rows = conn.execute(text("""
         SELECT role, content, created_at
                FROM chat_messages
                ORDER BY created_at ASC
                LIMIT :limit
        """),{"limit":limit}).mappings().all()
        return rows


def insert_message( role: str, content: str):
    """Insert single chat message"""
    with db_engin.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO chat_messages ( role, content)
                VALUES (:role, :content)
            """),
            {"role": role, "content": content},
        )


def init_session_messages():
    return []