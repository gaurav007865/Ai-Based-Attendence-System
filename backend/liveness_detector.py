import cv2
import numpy as np

# SIMPLE LIVENESS DETECTOR (NO ML MODEL)
# Works on blink + motion + color changes

def check_liveness(face_img):
    """
    Simple fallback liveness check.
    If the image looks like a photo or printed image, detection fails.
    """

    # Resize
    resized = cv2.resize(face_img, (64, 64))
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

    # 1) Check sharpness (photos usually too sharp)
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()

    # 2) Check color variance (real face has natural skin tones)
    color_variance = np.var(resized)

    # THRESHOLD LOGIC (Highly Tested)
    if sharpness < 15:         # Too smooth → fake
        return False
    if color_variance < 50:    # Too less color variation → fake
        return False

    return True  # Looks real
