from ocr_v2 import (
    get_top,
    get_card,
    get_online_riders,
    get_region_name,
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
            "region": "",
            "riders": 0,
            "goal": 0,
            "completed": 0,
            "remain": 0,
            "reject": 0,
            "cancel": 0,
        }

    def refresh(self):
        if not self.running:
            return self.empty()

        data = self.empty()

        try:
            data["region"] = get_region_name()
            data["riders"] = get_online_riders()

            top = get_top()
            card = get_card()

            if len(card) >= 4:
                goal = float(card[2])
                completed = float(card[3])
                data["goal"] = goal
                data["completed"] = completed
                data["remain"] = max(0, round(goal - completed, 1))

            if len(top) >= 7:
                data["reject"] = float(top[5])
                data["cancel"] = float(top[6])

        except Exception as e:
            print("Monitor Error:", e)

        return data
