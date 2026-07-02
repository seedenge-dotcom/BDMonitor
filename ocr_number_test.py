from PIL import ImageGrab, ImageOps
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = ImageGrab.grab(bbox=(470, 270, 700, 360))

# 흑백 + 확대
img = img.convert("L")
img = ImageOps.autocontrast(img)
img = img.resize((img.width * 4, img.height * 4))

text = pytesseract.image_to_string(
    img,
    config="--psm 6"
)

print("원본 OCR:", repr(text))

numbers = re.findall(r'\d+', text)

if numbers:
    print("운행기사:", numbers[-1])
else:
    print("인식실패")

input()