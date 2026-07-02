import customtkinter as ctk
from datetime import datetime

from monitor import Monitor
from config import Config
from notifier import Notifier
from logger import Logger

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("BD Monitor Pro")
        self.geometry("620x780")
        self.resizable(False, False)

        self.monitor = Monitor()
        self.config = Config()
        self.logger = Logger()

        self.notifier = Notifier(
            self.config.get_token(),
            self.config.get_chat_id()
        )

        self.monitoring = False

        self.build_ui()

    def build_ui(self):

        title = ctk.CTkLabel(
            self,
            text="BD Monitor Pro",
            font=("맑은 고딕",30,"bold")
        )
        title.pack(pady=(20,5))

        sub = ctk.CTkLabel(
            self,
            text="Delivery Operation Center",
            font=("맑은 고딕",13)
        )
        sub.pack()

        self.status = ctk.CTkLabel(
            self,
            text="🟢 실시간 운영중",
            font=("맑은 고딕",18,"bold"),
            text_color="#2ecc71"
        )

        self.status.pack(pady=20)

        card = ctk.CTkFrame(self)

        card.pack(
            padx=20,
            fill="x"
        )

        self.rider = ctk.CTkLabel(
            card,
            text="👤 온라인 기사 : 0명",
            font=("맑은 고딕",20)
        )

        self.rider.pack(
            anchor="w",
            padx=20,
            pady=(20,10)
        )

        self.goal = ctk.CTkLabel(
            card,
            text="🎯 목표 : 0건",
            font=("맑은 고딕",20)
        )

        self.goal.pack(
            anchor="w",
            padx=20,
            pady=8
        )

        self.complete = ctk.CTkLabel(
            card,
            text="✅ 완료 : 0건",
            font=("맑은 고딕",20)
        )

        self.complete.pack(
            anchor="w",
            padx=20,
            pady=8
        )

        self.remain = ctk.CTkLabel(
            card,
            text="📦 남은 물량 : 0건",
            font=("맑은 고딕",24,"bold"),
            text_color="#ff5555"
        )

        self.remain.pack(
            anchor="w",
            padx=20,
            pady=(10,20)
        )

        button_frame = ctk.CTkFrame(self)

        button_frame.pack(pady=20)

        self.btn_start = ctk.CTkButton(
            button_frame,
            text="▶ 시작",
            width=120,
            command=self.start_monitor
        )

        self.btn_start.grid(
            row=0,
            column=0,
            padx=5
        )

        self.btn_stop = ctk.CTkButton(
            button_frame,
            text="■ 중지",
            width=120,
            fg_color="#d9534f",
            hover_color="#c9302c",
            command=self.stop_monitor
        )

        self.btn_stop.grid(
            row=0,
            column=1,
            padx=5
        )

        self.btn_setting = ctk.CTkButton(
            button_frame,
            text="⚙ 설정",
            width=120,
            command=self.open_setting
        )

        self.btn_setting.grid(
            row=0,
            column=2,
            padx=5
        )

        self.btn_test = ctk.CTkButton(
            button_frame,
            text="📱 테스트",
            width=120,
            command=self.telegram_test
        )

        self.btn_test.grid(
            row=0,
            column=3,
            padx=5
        )

        ctk.CTkLabel(
            self,
            text="운영 로그",
            font=("맑은 고딕",18,"bold")
        ).pack()

        self.log = ctk.CTkTextbox(
            self,
            width=560,
            height=230,
            font=("Consolas",13)
        )

        self.log.pack(pady=10)

        bottom = ctk.CTkFrame(self)

        bottom.pack(
            fill="x",
            side="bottom"
        )

        self.clock = ctk.CTkLabel(
            bottom,
            text=""
        )

        self.clock.pack(
            side="left",
            padx=15,
            pady=10
        )

        self.version = ctk.CTkLabel(
            bottom,
            text="Version 1.1"
        )

        self.version.pack(
            side="right",
            padx=15
        )

        self.add_log("BD Monitor Pro 시작")

        self.update_clock()
    def add_log(self, message):

        line = self.logger.write(message)

        self.log.insert("end", line + "\n")

        self.log.see("end")

    def telegram_test(self):

        ok = self.notifier.test()

        if ok:
            self.add_log("텔레그램 테스트 성공")
        else:
            self.add_log("텔레그램 테스트 실패")

    def start_monitor(self):

        if self.monitoring:
            return

        self.monitor.start()

        self.monitoring = True

        self.status.configure(
            text="🟢 실시간 운영중",
            text_color="#2ecc71"
        )

        self.add_log("실시간 운영 시작")

        self.refresh()

    def stop_monitor(self):

        self.monitor.stop()

        self.monitoring = False

        self.status.configure(
            text="🔴 운영 중지",
            text_color="#ff5555"
        )

        self.add_log("운영 중지")

    def open_setting(self):

        win = ctk.CTkToplevel(self)

        win.title("설정")

        win.geometry("420x380")

        ctk.CTkLabel(
            win,
            text="환경 설정",
            font=("맑은 고딕",22,"bold")
        ).pack(pady=20)

        ctk.CTkLabel(win,text="Telegram Bot Token").pack()

        token = ctk.CTkEntry(win,width=340)

        token.pack(pady=5)

        token.insert(0,self.config.get_token())

        ctk.CTkLabel(win,text="Telegram Chat ID").pack()

        chat = ctk.CTkEntry(win,width=340)

        chat.pack(pady=5)

        chat.insert(0,self.config.get_chat_id())

        ctk.CTkLabel(win,text="새로고침(초)").pack()

        refresh = ctk.CTkEntry(win,width=120)

        refresh.pack(pady=5)

        refresh.insert(
            0,
            str(self.config.get_refresh())
        )

        def save():

            self.config.set(
                "telegram_token",
                token.get()
            )

            self.config.set(
                "telegram_chat_id",
                chat.get()
            )

            self.config.set(
                "refresh",
                int(refresh.get())
            )

            self.notifier.set_token(
                token.get()
            )

            self.notifier.set_chat_id(
                chat.get()
            )

            self.add_log("설정 저장")

            win.destroy()

        ctk.CTkButton(
            win,
            text="저장",
            width=180,
            command=save
        ).pack(pady=25)

    def refresh(self):

        if not self.monitoring:
            return

        data = self.monitor.refresh()

        self.rider.configure(
            text=f"👤 온라인 기사 : {data['riders']}명"
        )

        self.goal.configure(
            text=f"🎯 목표 : {data['goal']}건"
        )

        self.complete.configure(
            text=f"✅ 완료 : {data['completed']}건"
        )

        self.remain.configure(
            text=f"📦 남은 물량 : {data['remain']}건"
        )

        if data["riders"] <= self.config.get_alarm_rider():

            self.status.configure(
                text="🔴 기사 부족",
                text_color="#ff4444"
            )

            self.notifier.rider_alarm(
                data["riders"]
            )

        else:

            self.status.configure(
                text="🟢 실시간 운영중",
                text_color="#2ecc71"
            )

        if data["remain"] >= self.config.get_alarm_remain():

            self.notifier.remain_alarm(
                data["remain"]
            )

        self.after(
            self.config.get_refresh() * 1000,
            self.refresh
        )

    def update_clock(self):

        self.clock.configure(
            text=datetime.now().strftime(
                "%Y-%m-%d  %H:%M:%S"
            )
        )

        self.after(
            1000,
            self.update_clock
        )