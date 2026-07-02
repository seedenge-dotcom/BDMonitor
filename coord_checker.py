import tkinter as tk
from pynput import mouse

root = tk.Tk()
root.title("좌표 확인기 (Ctrl+C 종료)")
root.geometry("320x140")
root.attributes("-topmost", True)

label = tk.Label(root, text="마우스를 움직여 보세요", font=("맑은 고딕", 16))
label.pack(pady=10)

rgb_label = tk.Label(root, text="", font=("맑은 고딕", 11))
rgb_label.pack()


def on_move(x, y):
    label.config(text=f"X : {x}    Y : {y}")


listener = mouse.Listener(on_move=on_move)
listener.start()

root.mainloop()