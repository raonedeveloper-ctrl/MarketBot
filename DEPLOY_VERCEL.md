# Deploy to Vercel (Webhook mode)

## 1) Create Vercel project
- Login at https://vercel.com (GitHub login works; no card needed).
- New Project → import this repo.
- Vercel auto-detects the Python function at `api/telegram.py`.

## 2) Environment Variables (Project → Settings → Environment)
```
API_TOKEN=<your telegram bot token>
WEBHOOK_SECRET=<random string>        # optional but recommended
# If using Supabase (optional):
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_SERVICE_KEY=<service role key>
```

## 3) Deploy
- Push to GitHub → Vercel builds & deploys automatically.

## 4) Set Telegram webhook (one time)
```
PUBLIC_URL=https://<your-app>.vercel.app
curl -X GET "https://api.telegram.org/bot${API_TOKEN}/setWebhook?url=${PUBLIC_URL}/webhook&secret_token=${WEBHOOK_SECRET}"
```

## 5) Delete webhook (optional for debugging)
```
curl -X GET "https://api.telegram.org/bot${API_TOKEN}/deleteWebhook?drop_pending_updates=true"
```

## Notes
- Vercel file system is ephemeral; do not rely on local JSON/SQLite for durable storage.
- Enable Supabase via environment variables to persist data.
- Existing handlers/business logic remain unchanged; all traffic comes via `/webhook`.
