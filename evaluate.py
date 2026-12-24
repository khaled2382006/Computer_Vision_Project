"""Evaluate gesture recognition on dataset/<GESTURE NAME>/*.jpg"""
import glob
import os
import cv2
import matplotlib.pyplot as plt
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, classification_report
from gestures import recognize_gesture_v2


def preprocess(img):
    """Resize to width 640 and remove noise."""
    h, w = img.shape[:2]
    img = cv2.resize(img, (640, int(h * 640 / w)))
    return cv2.GaussianBlur(img, (3, 3), 0)


def augment(img):
    """Original, two rotations, darker and brighter versions."""
    h, w = img.shape[:2]
    yield "original", img
    for angle in (-15, 15):
        m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        yield f"rotate {angle}", cv2.warpAffine(img, m, (w, h), borderMode=cv2.BORDER_REPLICATE)
    yield "darker", cv2.convertScaleAbs(img, alpha=0.6)
    yield "brighter", cv2.convertScaleAbs(img, alpha=1.3, beta=20)


def predict(detector, img):
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    return recognize_gesture_v2(result.hand_landmarks[0]) if result.hand_landmarks else "NO HAND"


def main():
    options = vision.HandLandmarkerOptions(
        base_options=mp_python.BaseOptions(model_asset_path="hand_landmarker.task"),
        running_mode=vision.RunningMode.IMAGE, num_hands=1)
    y_true, y_pred, kinds = [], [], []
    with vision.HandLandmarker.create_from_options(options) as detector:
        for path in glob.glob("dataset/*/*.jpg"):
            img = cv2.imread(path)
            if img is None:
                continue
            label = os.path.basename(os.path.dirname(path))
            for kind, version in augment(preprocess(img)):
                y_true.append(label)
                y_pred.append(predict(detector, version))
                kinds.append(kind)
    if not y_true:
        raise SystemExit("No images in dataset/. Run collect_data.py first.")

    os.makedirs("results", exist_ok=True)
    text = f"Accuracy: {accuracy_score(y_true, y_pred):.3f}\n\n"
    text += classification_report(y_true, y_pred, zero_division=0)
    for kind in dict.fromkeys(kinds):
        idx = [i for i, k in enumerate(kinds) if k == kind]
        acc = accuracy_score([y_true[i] for i in idx], [y_pred[i] for i in idx])
        text += f"\n{kind}: {acc:.3f}"
    print(text)
    with open("results/metrics.txt", "w") as f:
        f.write(text)
    ConfusionMatrixDisplay.from_predictions(y_true, y_pred, xticks_rotation=90)
    plt.tight_layout()
    plt.savefig("results/confusion_matrix.png", dpi=150)


if __name__ == "__main__":
    main()
