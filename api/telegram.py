import os
from typing import Any, Dict, Tuple

import aiogram
from fastapi import FastAPI, Request, Response
from aiogram.types import Update

API_TOKEN = os.getenv("API_TOKEN")
if not API_TOKEN:
    raise RuntimeError("Set API_TOKEN env var")

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

AIOGRAM_VER: Tuple[int, int] = tuple(int(x) for x in aiogram.__version__.split(".")[:2])

try:
    from main import dp, bot as main_bot  # type: ignore
except Exception as exc:  # pragma: no cover - deployment guard
    raise RuntimeError("Cannot import dispatcher 'dp'. Expose it from your project without re-registering handlers.") from exc

bot = main_bot

app = FastAPI()


@app.post("/api/telegram.py")
async def telegram_webhook(request: Request) -> Response:
    if WEBHOOK_SECRET:
        header = request.headers.get("X-Telegram-Bot-Api-Secret-Token")
        if header != WEBHOOK_SECRET:
            return Response(status_code=403)

    data: Dict[str, Any] = await request.json()
    update = Update(**data)

    if AIOGRAM_VER[0] >= 3:
        await dp.feed_update(bot, update)  # type: ignore[attr-defined]
    else:
        await dp.process_updates([update])  # type: ignore[attr-defined]

    return Response(status_code=200)


@app.get("/api/telegram.py")
async def health() -> Dict[str, Any]:
    return {"ok": True, "aiogram": aiogram.__version__}
