from pathlib import Path

import cv2
import numpy as np


def detect_typing_box_from_image(img_bgr):
    if img_bgr is None or img_bgr.size == 0:
        return None

    image_height, image_width = img_bgr.shape[:2]
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

    lower_white = np.array([0, 0, 170], dtype=np.uint8)
    upper_white = np.array([180, 45, 255], dtype=np.uint8)
    white_mask = cv2.inRange(hsv, lower_white, upper_white)

    kernel_close = cv2.getStructuringElement(cv2.MORPH_RECT, (11, 11))
    kernel_open = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
    white_mask = cv2.morphologyEx(white_mask, cv2.MORPH_CLOSE, kernel_close)
    white_mask = cv2.morphologyEx(white_mask, cv2.MORPH_OPEN, kernel_open)

    contours, _ = cv2.findContours(
        white_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    best_box = None
    best_score = -1.0

    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        area = w * h

        if area < image_width * image_height * 0.005:
            continue
        if w < image_width * 0.15:
            continue
        if h < image_height * 0.05:
            continue

        aspect_ratio = w / max(h, 1)
        if aspect_ratio < 2.0 or aspect_ratio > 10.0:
            continue

        center_x = x + w / 2.0
        center_y = y + h / 2.0

        area_score = area / (image_width * image_height)
        horizontal_center_score = 1.0 - abs(center_x - image_width / 2.0) / (
            image_width / 2.0
        )
        vertical_target = image_height * 0.75
        vertical_score = 1.0 - min(
            abs(center_y - vertical_target) / (image_height * 0.35), 1.0
        )

        roi = hsv[y : y + h, x : x + w]
        mean_sat = float(np.mean(roi[:, :, 1]))
        mean_val = float(np.mean(roi[:, :, 2]))
        whiteness_score = (1.0 - min(mean_sat / 80.0, 1.0)) * 0.5 + min(
            mean_val / 255.0, 1.0
        ) * 0.5

        score = (
            (area_score * 0.9)
            + (horizontal_center_score * 1.2)
            + (vertical_score * 1.3)
            + (whiteness_score * 1.5)
        )

        if score > best_score:
            best_score = score
            best_box = {
                "top": int(y),
                "left": int(x),
                "width": int(w),
                "height": int(h),
            }

    return best_box


def detect_typing_box_from_path(image_path):
    image_path = Path(image_path)
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    return detect_typing_box_from_image(img)


def render_detection_debug_image(img_bgr, box):
    debug_image = img_bgr.copy()
    if box is None:
        return debug_image

    x = box["left"]
    y = box["top"]
    w = box["width"]
    h = box["height"]
    cv2.rectangle(debug_image, (x, y), (x + w, y + h), (0, 255, 0), 3)
    cv2.putText(
        debug_image,
        "Detected typing panel",
        (x, max(20, y - 10)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2,
        cv2.LINE_AA,
    )
    return debug_image
