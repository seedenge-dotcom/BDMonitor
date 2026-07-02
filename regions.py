from datetime import datetime

REGIONS = {
    "morning": {"left": 203, "top": 448, "width": 320, "height": 190},
    "lunch_peak": {"left": 526, "top": 448, "width": 320, "height": 190},
    "lunch_nonpeak": {"left": 844, "top": 448, "width": 320, "height": 190},
    "dinner_peak": {"left": 1162, "top": 448, "width": 320, "height": 190},
    "dinner_nonpeak": {"left": 1478, "top": 448, "width": 320, "height": 190},
}

def current_region():
    now = datetime.now()
    minute = now.hour * 60 + now.minute
    weekend = now.weekday() >= 5

    if 360 <= minute < 660:
        return "morning"

    if weekend:
        if 660 <= minute < 840:
            return "lunch_peak"
        if 840 <= minute < 1015:
            return "lunch_nonpeak"
    else:
        if 660 <= minute < 780:
            return "lunch_peak"
        if 780 <= minute < 1015:
            return "lunch_nonpeak"

    if 1015 <= minute < 1200:
        return "dinner_peak"

    return "dinner_nonpeak"
