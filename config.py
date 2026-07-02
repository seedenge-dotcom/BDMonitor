import json
import os


CONFIG_FILE = "config.json"


DEFAULT_CONFIG = {
    "refresh": 5,
    "telegram_token": "",
    "telegram_chat_id": "",
    "alarm_rider": 2,
    "alarm_remain": 20,
    "theme": "dark",
    "window_top": True
}


class Config:

    def __init__(self):
        self.data = DEFAULT_CONFIG.copy()
        self.load()

    def load(self):

        if not os.path.exists(CONFIG_FILE):
            self.save()
            return

        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                self.data = json.load(f)

        except Exception:
            self.data = DEFAULT_CONFIG.copy()
            self.save()

    def save(self):

        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(
                self.data,
                f,
                indent=4,
                ensure_ascii=False
            )

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value
        self.save()

    def get_refresh(self):
        return int(self.data.get("refresh", 5))

    def get_alarm_rider(self):
        return int(self.data.get("alarm_rider", 2))

    def get_alarm_remain(self):
        return int(self.data.get("alarm_remain", 20))

    def get_token(self):
        return self.data.get("telegram_token", "")

    def get_chat_id(self):
        return self.data.get("telegram_chat_id", "")