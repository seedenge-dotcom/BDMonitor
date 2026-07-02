import re
import cv2
import mss
import numpy as np
import pytesseract

from regions import REGIONS, current_region

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

TOP_STATS = {"left":213,"top":166,"width":1534,"height":200}
ONLINE_REGION = {"left":500,"top":150,"width":1100,"height":820}
TIME_REGION = {"left":1180,"top":620,"width":560,"height":360}

def capture(region):
    with mss.mss() as sct:
        return np.array(sct.grab(region))

def preprocess(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    return cv2.threshold(gray, 170, 255, cv2.THRESH_BINARY)[1]

def ocr(region):
    img = preprocess(capture(region))
    return pytesseract.image_to_string(img, lang="kor+eng")

def numbers(text):
    return re.findall(r"\d+\.\d+|\d+", text)

def get_online_riders():
    text = ocr(ONLINE_REGION)
    return text.count("배달중") + text.count("대기중")

def get_top():
    return numbers(ocr(TOP_STATS))

def get_card():
    return numbers(ocr(REGIONS[current_region()]))

def get_region_name():
    return current_region()

def get_time_table():
    return ocr(TIME_REGION)

if __name__ == "__main__":
    print("현재 시간대:", get_region_name())
    print("카드:", get_card())
