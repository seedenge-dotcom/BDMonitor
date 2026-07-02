from datetime import datetime
import os


class Logger:

    def __init__(self):

        os.makedirs("logs", exist_ok=True)

        self.filename = os.path.join(
            "logs",
            datetime.now().strftime("%Y-%m-%d") + ".log"
        )

    def write(self, message):

        now = datetime.now().strftime("%H:%M:%S")

        line = f"[{now}] {message}"

        with open(
            self.filename,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(line + "\n")

        return line