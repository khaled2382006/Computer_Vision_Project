"""Collect test images. SPACE = start a 30-photo burst, Q = quit."""
import os
import time
import cv2

GESTURES = ["OPEN PALM", "CLOSED FIST", "ONE FINGER", "TWO FINGERS", "THREE FINGERS",
            "THUMBS UP", "THUMBS DOWN", "OK SIGN", "VOLUME MODE"]
COUNT = 30

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
for name in GESTURES:
    folder = os.path.join("dataset", name)
    os.makedirs(folder, exist_ok=True)
    saved, recording, last = 0, False, 0.0
    while saved < COUNT:
        ok, frame = cap.read()
        if not ok:
            raise SystemExit("Camera not available")
        frame = cv2.flip(frame, 1)
        if recording and time.time() - last > 0.4:
            cv2.imwrite(os.path.join(folder, f"{time.time_ns()}.jpg"), frame)
            saved, last = saved + 1, time.time()
        view = frame.copy()
        text = f"{name}: {saved}/{COUNT}" + ("" if recording else "  (press SPACE)")
        cv2.putText(view, text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("Collect", view)
        key = cv2.waitKey(1) & 0xFF
        if key == ord(" "):
            recording = True
        elif key == ord("q"):
            raise SystemExit
cap.release()
cv2.destroyAllWindows()