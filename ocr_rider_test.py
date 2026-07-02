from PIL import ImageGrab, ImageOps
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = ImageGrab.grab(bbox=(450, 230, 550, 300))

img = img.convert("L")
img = ImageOps.autocontrast(img)
img = img.resize((img.width * 10, img.height * 10))

img.save("online_debug3.png")

text = pytesseract.image_to_string(
    img,
    config="--psm 7"
)

print("OCR:", repr(text))

input()