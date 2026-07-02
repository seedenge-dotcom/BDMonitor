import requests


class Notifier:

    def __init__(self, token="", chat_id=""):

        self.token = token
        self.chat_id = chat_id

        self.last_rider_alarm = None
        self.last_remain_alarm = None

    def set_token(self, token):
        self.token = token

    def set_chat_id(self, chat_id):
        self.chat_id = chat_id

    def send(self, message):

        if not self.token or not self.chat_id:
            return False

        url = f"https://api.telegram.org/bot{self.token}/sendMessage"

        payload = {
            "chat_id": self.chat_id,
            "text": message
        }

        try:

            r = requests.post(
                url,
                data=payload,
                timeout=10
            )

            return r.status_code == 200

        except Exception:

            return False

    def test(self):

        return self.send(
            "✅ BD Monitor Pro 연결 성공"
        )

    def rider_alarm(self, riders):

        if self.last_rider_alarm == riders:
            return

        self.last_rider_alarm = riders

        msg = f"""🚨 기사 부족

현재 온라인 기사 : {riders}명

추가 출근 부탁드립니다.
"""

        self.send(msg)

    def remain_alarm(self, remain):

        if self.last_remain_alarm == remain:
            return

        self.last_remain_alarm = remain

        msg = f"""📦 남은 물량 증가

현재 남은 물량 : {remain}건

기사 추가 투입이 필요합니다.
"""

        self.send(msg)

    def goal_complete(self):

        self.send(
"""🎉 목표 달성

오늘 목표를 달성했습니다.

수고하셨습니다.
"""
        )

    def info(self, text):

        self.send(
            f"ℹ️ {text}"
        )