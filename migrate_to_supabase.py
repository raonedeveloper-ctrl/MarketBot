import json
import os
import sqlite3
from pathlib import Path

from supabase import create_client

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")
assert SUPABASE_URL and SUPABASE_SERVICE_KEY, "Set SUPABASE_URL and SUPABASE_SERVICE_KEY"

supa = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)


def upsert_json(name: str, table: str) -> None:
    path = DATA_DIR / name
    if not path.exists():
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        rows = data if isinstance(data, list) else [data]
        if rows:
            supa.table(table).upsert(rows).execute()
            print(f"Uploaded {len(rows)} from {name} -> {table}")
    except Exception as exc:
        print(f"Skip {name}: {exc}")


upsert_json("users.json", "users_json")
upsert_json("products.json", "catalog")
upsert_json("stats.json", "stats_json")

db_path = DATA_DIR / "database.db"
if db_path.exists():
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cur.fetchall()]
        if "leads" in tables:
            cur.execute("SELECT * FROM leads")
            cols = [desc[0] for desc in cur.description]
            rows = [dict(zip(cols, row)) for row in cur.fetchall()]
            if rows:
                supa.table("leads").upsert(rows).execute()
                print(f"Uploaded {len(rows)} rows from SQLite -> leads")
        conn.close()
    except Exception as exc:
        print(f"SQLite migrate skip: {exc}")
