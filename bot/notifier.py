import requests
import yaml

def send_telegram_message(message):
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    token = config["telegram_token"]
    chat_id = config["telegram_chat_id"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = {"chat_id": chat_id, "text": message}
    requests.post(url, data=data)
