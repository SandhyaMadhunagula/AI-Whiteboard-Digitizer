import cv2

def load_image(image_path: str):
    image = cv2.imread(image_path)

    print(type(image))

    return image

def convert_to_grayscale(image):
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    return gray_image

def remove_noise(gray_image):
    denoised_image = cv2.medianBlur(gray_image, 3)

    return denoised_image
def apply_threshold(gray_image):
    _, threshold_image = cv2.threshold(
        gray_image,
        150,
        255,
        cv2.THRESH_BINARY
    )

    return threshold_image
def convert_to_bgr(image):
    bgr_image = cv2.cvtColor(
        image,
        cv2.COLOR_GRAY2BGR
    )

    return bgr_image
