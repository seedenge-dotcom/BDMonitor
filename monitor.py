from ocr import (
    get_top,
    get_card,
    get_time_table,
)

class Monitor:

    def __init__(self):

        self.running = False

    def start(self):

        self.running = True

    def stop(self):

        self.running = False

    def empty(self):

        return {

            "riders": 0,

            "goal": 0,

            "completed": 0,

            "remain": 0,

            "reject": 0,

            "cancel": 0

        }

    def refresh(self):

        if not self.running:
            return self.empty()

        data = self.empty()

        try:

            top = get_top()

            card = get_card()

            data["riders"] = get_online_riders()

            # -----------------------
            # 카드
            # OCR 결과 예
            # ['173.5','38.2','52','102.8']
            # -----------------------

            if len(card) >= 4:

                goal = float(card[2])

                completed = float(card[3])

                data["goal"] = goal

                data["completed"] = completed

                if completed >= goal:

                    data["remain"] = 0

                else:

                    data["remain"] = round(
                        goal - completed,
                        1
                    )

            # -----------------------
            # 상단
            # -----------------------

            if len(top) >= 7:

                data["reject"] = float(top[5])

                data["cancel"] = float(top[6])

        except Exception as e:

            print(e)

        return data