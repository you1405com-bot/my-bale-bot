import requests

# توکنی که از بات‌فادر بله گرفتید را اینجا بگذارید
TOKEN = "1134264535:_MUKK6bosP4MbyeixsVYJ72Pcr36IHhCyXg"
BASE_URL = f"https://tapi.bale.ai/bot{TOKEN}"

def get_updates(offset):
    url = f"{BASE_URL}/getUpdates?offset={offset}"
    return requests.get(url).json()

def send_message(chat_id, text):
    url = f"{BASE_URL}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, json=payload)

# حلقه اصلی برای دریافت پیام‌ها
offset = 0
print("بات روشن شد!")

while True:
    updates = get_updates(offset)
    if "result" in updates and updates["result"]:
        for update in updates["result"]:
            offset = update["update_id"] + 1
            chat_id = update["message"]["chat"]["id"]
            text = update["message"].get("text", "")
            
            # جواب ربات به کاربر
            if text == "/start":
                send_message(chat_id, "سلام! من ربات شما هستم که روی بله اجرا می‌شوم.")
            else:
                send_message(chat_id, "پیام شما دریافت شد: " + text)
