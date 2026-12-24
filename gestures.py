"""Rule-based gesture recognition from the 21 MediaPipe hand landmarks."""
import math


# ===== Geometry & Gesture Recognition =====
def calculate_distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)


def count_fingers(lm):
    wrist = lm[0]
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]
    return [
        1 if calculate_distance(lm[t], wrist) > calculate_distance(lm[p], wrist) * 1.1 else 0
        for t, p in zip(tips, pips)
    ]


def detect_thumb(lm):
    palm_width = calculate_distance(lm[5], lm[17])
    away_from_pinky = calculate_distance(lm[4], lm[17]) > calculate_distance(lm[3], lm[17]) * 1.05
    away_from_index = calculate_distance(lm[4], lm[5]) > palm_width * 0.7
    return away_from_pinky and away_from_index


def recognize_gesture_v2(lm):
    fingers = count_fingers(lm)
    thumb_open = detect_thumb(lm)
    total = sum(fingers)
    palm_width = calculate_distance(lm[5], lm[17])
    hand_size = calculate_distance(lm[0], lm[9])
    thumb_tip, wrist = lm[4], lm[0]

    pinch = calculate_distance(lm[4], lm[8]) / hand_size
    others_up = 0
    for tip, pip in [(12, 10), (16, 14), (20, 18)]:
        if calculate_distance(lm[tip], lm[0]) > calculate_distance(lm[pip], lm[0]):
            others_up += 1
    if pinch < 0.35 and others_up >= 2:
        return "OK SIGN"

    if thumb_open and total == 0:
        if thumb_tip.y < wrist.y - palm_width * 0.5:
            return "THUMBS UP"
        if thumb_tip.y > wrist.y + palm_width * 0.5:
            return "THUMBS DOWN"

    if thumb_open and fingers == [1, 0, 0, 0]:
        return "VOLUME MODE"

    if total == 4:
        return "OPEN PALM"
    if total == 0:
        return "CLOSED FIST"
    if total == 1:
        return "ONE FINGER"
    if total == 2:
        return "TWO FINGERS"
    if total == 3:
        return "THREE FINGERS"
    return "UNKNOWN"
