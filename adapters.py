import logging
from typing import Any, Dict, List, Optional

try:
    from supabase_client import get_supabase
except Exception:  # pragma: no cover - fallback if local import fails
    def get_supabase() -> Optional[Any]:
        return None

logger = logging.getLogger("market-bot")


def supa_insert(table: str, row: Dict[str, Any]) -> bool:
    sb = get_supabase()
    if not sb:
        return False
    try:
        sb.table(table).insert(row).execute()
        return True
    except Exception as e:  # pragma: no cover - best effort logging
        logger.error(f"Supabase insert failed: {e}")
        return False


def supa_upsert(table: str, rows: List[Dict[str, Any]], on_conflict: Optional[str] = None) -> bool:
    sb = get_supabase()
    if not sb:
        return False
    try:
        query = sb.table(table).upsert(rows)
        if on_conflict:
            query = query.on_conflict(on_conflict)
        query.execute()
        return True
    except Exception as e:  # pragma: no cover - best effort logging
        logger.error(f"Supabase upsert failed: {e}")
        return False
