import tkinter as tk
from datetime import datetime

root = tk.Tk()

root.title("BD MONITOR")
root.geometry("500x450")
root.attributes("-topmost", True)

# ===== 임시 데이터 =====
# 나중에 OCR 함수로 교체
riders = 2
goal = 52
completed = 64.2
remain = 12.2


def get_period():
    now = datetime.now()
    current = now.hour * 60 + now.minute
    weekday = now.weekday()

    if 360 <= current <= 659:
        return "아침피크"

    if weekday < 5:
        if 660 <= current < 780:
            return "점심피크"
        if 780 <= current < 1015:
            return "오후논피크"
    else:
        if 660 <= current < 840:
            return "점심피크"
        if 840 <= current < 1015:
            return "오후논피크"

    if 1015 <= current < 1200:
        return "저녁피크"

    return "저녁논피크"


def update_screen():

    global riders
    global goal
    global completed
    global remain

    now = datetime.now().strftime("%H:%M:%S")

    period_label.config(
        text=f"현재구간 : {get_period()}"
    )

    rider_label.config(
        text=f"운행기사 : {riders}명"
    )

    goal_label.config(
        text=f"목표물량 : {goal}건"
    )

    completed_label.config(
        text=f"처리완료 : {completed}건"
    )

    remain_label.config(
        text=f"{remain}건 남음"
    )

    time_label.config(
        text=f"업데이트 : {now}"
    )

    root.after(5000, update_screen)


title = tk.Label(
    root,
    text="BD MONITOR",
    font=("맑은 고딕", 24, "bold")
)
title.pack(pady=15)

period_label = tk.Label(
    root,
    font=("맑은 고딕", 18, "bold")
)
period_label.pack(pady=5)

rider_label = tk.Label(
    root,
    font=("맑은 고딕", 18)
)
rider_label.pack(pady=5)

goal_label = tk.Label(
    root,
    font=("맑은 고딕", 18)
)
goal_label.pack(pady=5)

completed_label = tk.Label(
    root,
    font=("맑은 고딕", 18)
)
completed_label.pack(pady=5)

remain_label = tk.Label(
    root,
    font=("맑은 고딕", 34, "bold"),
    fg="red"
)
remain_label.pack(pady=25)

time_label = tk.Label(
    root,
    font=("맑은 고딕", 11)
)
time_label.pack(pady=15)

update_screen()

root.mainloop()