import requests
from config import API_USER_ID, API_TOKEN, API_CLIENT

CRON_URL = "https://habitica.com/api/v4/cron"

headers = {
    "x-api-user": API_USER_ID,
    "x-api-key": API_TOKEN,
    "x-client": API_CLIENT,
    "Content-Type": "application/json"
}

def main_loop():
    try:
        url = f"{CRON_URL}"
        resp = requests.post(url, headers=headers)
        if resp.ok:
            print(resp.text)
            # log_removal(msg)
        else:
            print(f"❌ Failed to cron: {resp.status_code} - {resp.text}")
    except Exception as e:
        print(f"⚠️ Error: {e}")


if __name__ == "__main__":
    main_loop()
