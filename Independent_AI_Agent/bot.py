import os
import time
import requests
from agent_core import process_agent_command, text_to_speech_audio

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_CHAT_IDS = [i.strip() for i in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if i.strip()]

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"}, timeout=10)
    except Exception as e:
        print(f"Send msg error: {e}")

def send_voice(chat_id, audio_path):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendVoice"
    try:
        with open(audio_path, 'rb') as audio_file:
            requests.post(url, data={"chat_id": chat_id}, files={"voice": audio_file}, timeout=20)
    except Exception as e:
        print(f"Send voice error: {e}")

def main_loop():
    if not BOT_TOKEN:
        print("⚠️ Telegram Bot Token not found in Environment Variables!")
        return

    print("🚀 Independent AI Growth Agent is running 24/7...")
    last_offset = 0

    while True:
        try:
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates?offset={last_offset}&timeout=30"
            res = requests.get(url, timeout=35).json()

            if res.get("ok"):
                for update in res.get("result", []):
                    last_offset = update["update_id"] + 1
                    msg = update.get("message", {})
                    chat_id = str(msg.get("chat", {}).get("id", ""))

                    if ALLOWED_CHAT_IDS and chat_id not in ALLOWED_CHAT_IDS:
                        continue

                    if "text" in msg:
                        user_text = msg["text"].strip()
                        print(f"[Command Received]: {user_text}")

                        reply_text = process_agent_command(user_text)
                        send_message(chat_id, reply_text)

                        audio_file = text_to_speech_audio(reply_text)
                        if audio_file and os.path.exists(audio_file):
                            send_voice(chat_id, audio_file)

        except Exception as e:
            print(f"Polling Error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main_loop()
