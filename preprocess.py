import cv2
import numpy as np


def deskew(image):
    coords = np.column_stack(np.where(image > 0))
    if len(coords) == 0:
        return image

    angle = cv2.minAreaRect(coords)[-1]

    if angle < -45:
        angle = -(90 + angle)
    else:
        angle = -angle

    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)

    M = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(
        image, M, (w, h),
        flags=cv2.INTER_CUBIC,
        borderMode=cv2.BORDER_REPLICATE
    )

    return rotated


def remove_noise(image):
    return cv2.medianBlur(image, 3)


def enhance_contrast(image):
    return cv2.equalizeHist(image)


def adaptive_threshold(image):
    return cv2.adaptiveThreshold(
        image, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11, 2
    )


def morphology_clean(image):
    kernel = np.ones((1, 1), np.uint8)
    image = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel)
    return image


def preprocess_image(pil_image):
    # Convert PIL → OpenCV
    img = np.array(pil_image)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Noise removal
    denoised = remove_noise(gray)

    # Contrast enhancement
    contrast = enhance_contrast(denoised)

    # Adaptive threshold (better than OTSU for uneven lighting)
    thresh = adaptive_threshold(contrast)

    # Deskew (fix rotated text)
    deskewed = deskew(thresh)

    # Morphological cleanup
    cleaned = morphology_clean(deskewed)

    return cleaned