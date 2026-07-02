from PIL import ImageGrab

img = ImageGrab.grab()

img.save("coupang_top.png")

print("저장완료")