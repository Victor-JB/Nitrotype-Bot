import cv2
import numpy as np
import pytesseract


def ensure_tesseract_available():
    try:
        pytesseract.get_tesseract_version()
    except Exception as exc:
        raise RuntimeError(
            "Tesseract OCR is not installed or not available in PATH. "
            "Install it before running this app."
        ) from exc


def _is_empty_highlight_tile(blue_mask):
    contours, _ = cv2.findContours(
        blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    if not contours:
        return False

    main_contour = max(contours, key=cv2.contourArea)
    contour_area = cv2.contourArea(main_contour)
    if contour_area < 250:
        return False

    x, y, w, h = cv2.boundingRect(main_contour)
    roi = blue_mask[y : y + h, x : x + w]
    total_pixels = roi.size
    if total_pixels == 0:
        return False

    blue_pixels = cv2.countNonZero(roi)
    hole_ratio = (total_pixels - blue_pixels) / total_pixels
    return hole_ratio < 0.03


def _build_combined_color_mask(img_array):
    lower_blue = np.array([220, 130, 10], dtype=np.uint8)
    upper_blue = np.array([255, 180, 90], dtype=np.uint8)
    blue_mask = cv2.inRange(img_array, lower_blue, upper_blue)

    red_rgb = np.array([0xD6, 0x2F, 0x3B], dtype=np.uint8)
    red_bgr = np.array([red_rgb[2], red_rgb[1], red_rgb[0]], dtype=np.uint8)
    tolerance = np.array([20, 20, 20], dtype=np.uint8)
    lower_red = np.clip(red_bgr.astype(np.int16) - tolerance, 0, 255).astype(np.uint8)
    upper_red = np.clip(red_bgr.astype(np.int16) + tolerance, 0, 255).astype(np.uint8)
    red_mask = cv2.inRange(img_array, lower_red, upper_red)

    combined_mask = cv2.bitwise_or(blue_mask, red_mask)
    return blue_mask, combined_mask


def extract_typing_text_from_memory(img_array):
    blue_mask, combined_mask = _build_combined_color_mask(img_array)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    combined_mask_morph = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)

    gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    final_image = cv2.bitwise_xor(thresh, combined_mask_morph)

    custom_config = r"--oem 3 --psm 6"
    text = pytesseract.image_to_string(final_image, config=custom_config)

    clean_text = text.replace("\n", " ").rstrip()
    if _is_empty_highlight_tile(blue_mask) and not clean_text.startswith(" "):
        clean_text = " " + clean_text
    return clean_text


def extract_typing_text(image_path):
    image = cv2.imread(str(image_path))
    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    return extract_typing_text_from_memory(image)
