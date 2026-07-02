from PIL import ImageGrab
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# 온라인 3명 영역
img = ImageGrab.grab(bbox=(500, 280, 700, 380))

text = pytesseract.image_to_string(img, lang="eng")

print("결과:")
print(text)

input()