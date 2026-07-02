import customtkinter as ctk
from monitor_v2 import Monitor

ctk.set_appearance_mode("Dark")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BD Monitor Pro v2")
        self.geometry("520x420")

        self.monitor = Monitor()

        self.lbl_region = ctk.CTkLabel(self, text="시간대 : -", font=("맑은 고딕",18))
        self.lbl_region.pack(pady=10)

        self.lbl_rider = ctk.CTkLabel(self, text="기사 : 0")
        self.lbl_rider.pack()

        self.lbl_goal = ctk.CTkLabel(self, text="목표 : 0")
        self.lbl_goal.pack()

        self.lbl_complete = ctk.CTkLabel(self, text="완료 : 0")
        self.lbl_complete.pack()

        self.lbl_remain = ctk.CTkLabel(self, text="남은물량 : 0")
        self.lbl_remain.pack(pady=10)

        ctk.CTkButton(self, text="시작", command=self.start).pack()

    def start(self):
        self.monitor.start()
        self.refresh()

    def refresh(self):
        data = self.monitor.refresh()

        self.lbl_region.configure(text=f"시간대 : {data['region']}")
        self.lbl_rider.configure(text=f"기사 : {data['riders']}")
        self.lbl_goal.configure(text=f"목표 : {data['goal']}")
        self.lbl_complete.configure(text=f"완료 : {data['completed']}")
        self.lbl_remain.configure(text=f"남은물량 : {data['remain']}")

        self.after(5000, self.refresh)

if __name__ == "__main__":
    app = App()
    app.mainloop()
