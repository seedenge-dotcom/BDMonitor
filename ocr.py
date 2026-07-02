TIME_REGION = {
    "left": 1180,
    "top": 620,
    "width": 560,
    "height": 360
}
import re
import cv2
import mss
import numpy as np
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# ==========================
# 상단 실적
# ==========================

TOP_STATS = {
    "left": 213,
    "top": 166,
    "width": 1534,
    "height": 200
}

# ==========================
# 저녁 논피크 카드
# ==========================

EVENING_NONPEAK = {
    "left": 1469,
    "top": 426,
    "width": 276,
    "height": 186
}

# ==========================
# 기사현황
# ==========================

ONLINE_REGION = {
    "left": 500,
    "top": 150,
    "width": 1100,
    "height": 820
}


def capture(region):

    with mss.mss() as sct:

        img = np.array(
            sct.grab(region)
        )

    return img


def preprocess(img):

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGRA2GRAY
    )

    gray = cv2.resize(
        gray,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
    )

    gray = cv2.threshold(
        gray,
        170,
        255,
        cv2.THRESH_BINARY
    )[1]

    return gray


def ocr(region):

    img = capture(region)

    img = preprocess(img)

    text = pytesseract.image_to_string(
        img,
        lang="kor+eng"
    )

    return text


def numbers(text):

    return re.findall(
        r"\d+\.\d+|\d+",
        text
    )
def get_online_riders():

    text = ocr(ONLINE_REGION)

    print("\n========== 기사 OCR ==========")
    print(text)
    print("==============================")

    riders = (
        text.count("배달중")
        + text.count("대기중")
    )

    return riders


def get_top():

    text = ocr(TOP_STATS)

    print("\n========== 상단 OCR ==========")
    print(text)
    print("==============================")

    return numbers(text)


def get_card():

    text = ocr(EVENING_NONPEAK)

    print("\n========== 카드 OCR ==========")
    print(text)
    print("==============================")

    return numbers(text)


if __name__ == "__main__":

    print("기사 :", get_online_riders())
    print("상단 :", get_top())
    print("카드 :", get_card())
def get_time_table():

    text = ocr(TIME_REGION)

    print("\n========== 시간대 OCR ==========")
    print(text)
    print("==============================")

    return text