from paddleocr import PaddleOCR
import cv2
import numpy as np

# Initialize OCR (optimized)
ocr = PaddleOCR(
    use_angle_cls=True,
    lang='en',
    use_space_char=True,
    show_log=False
)


def extract_text(image, return_details=False, min_conf=0.5):
    """
    Extract text from image using PaddleOCR

    Args:
        image: preprocessed image (numpy array)
        return_details: return bounding boxes + confidence
        min_conf: filter low-confidence text

    Returns:
        text OR (text, detailed_data)
    """

    # Run OCR
    result = ocr.ocr(image, cls=True)

    text_lines = []
    detailed_data = []

    if not result:
        return "" if not return_details else ("", [])

    for line in result:
        for word_info in line:
            bbox, (text, conf) = word_info

            # Filter low confidence
            if conf < min_conf:
                continue

            text_lines.append(text)

            detailed_data.append({
                "text": text,
                "confidence": float(conf),
                "bbox": bbox
            })

    full_text = " ".join(text_lines)

    if return_details:
        return full_text, detailed_data

    return full_text


def extract_text_with_layout(image):
    """
    Preserve line-wise structure (better for parsing)
    """

    result = ocr.ocr(image, cls=True)

    lines = []

    if not result:
        return ""

    for line in result:
        line_text = []
        for word_info in line:
            text = word_info[1][0]
            line_text.append(text)

        lines.append(" ".join(line_text))

    return "\n".join(lines)


def draw_ocr_boxes(image, details):
    """
    Draw bounding boxes on image (for debugging / UI)
    """

    img = image.copy()
    img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

    for item in details:
        bbox = np.array(item["bbox"]).astype(int)

        cv2.polylines(img, [bbox], isClosed=True, color=(0, 255, 0), thickness=2)
        cv2.putText(
            img,
            item["text"],
            tuple(bbox[0]),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 255),
            1
        )

    return img