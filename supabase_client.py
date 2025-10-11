import os
from typing import Optional, Any

try:
    from supabase import Client, create_client
except Exception:  # pragma: no cover - supabase optional
    Client = Any  # type: ignore
    create_client = None  # type: ignore

_sb: Optional[Client] = None


def get_supabase() -> Optional[Client]:
    global _sb
    if _sb is not None:
        return _sb
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_SERVICE_KEY")
    if not (url and key and create_client):
        return None
    try:
        _sb = create_client(url, key)  # type: ignore[arg-type]
    except Exception:
        return None
    return _sb
