import os
import requests

API_TOKEN = os.getenv("API_TOKEN")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
PUBLIC_URL = os.getenv("PUBLIC_URL")

assert API_TOKEN and PUBLIC_URL, "Set API_TOKEN and PUBLIC_URL"

base_url = PUBLIC_URL.rstrip("/")
url = f"https://api.telegram.org/bot{API_TOKEN}/setWebhook"
params = {"url": f"{base_url}/webhook"}
if WEBHOOK_SECRET:
    params["secret_token"] = WEBHOOK_SECRET

response = requests.get(url, params=params, timeout=15)
print(response.json())
