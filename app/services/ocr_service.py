from pathlib import Path
import shutil
from fastapi import UploadFile
from app.utils.image_preprocessing import (
    load_image,
    convert_to_grayscale,
    remove_noise,
    apply_threshold,
    convert_to_bgr,
)
from paddleocr import PaddleOCR


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)#creating a fldr for uploded img to save
def save_uploaded_file(file: UploadFile) -> str:
    """
    Saves the uploaded file to the uploads folder.

    Returns:
        str: Path of the saved file.
    """
    file_path = UPLOAD_DIR / file.filename
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return str(file_path)
def preprocess_image(image_path: str):
    image = load_image(image_path)
    print("Original shape:", image.shape)

    gray_image = convert_to_grayscale(image)
    print("Gray shape:", gray_image.shape)

    denoised_image = remove_noise(gray_image)
    print("Denoised shape:", denoised_image.shape)

    threshold_image = apply_threshold(denoised_image)
    print("Threshold shape:", threshold_image.shape)

    bgr_image = convert_to_bgr(threshold_image)
    print("BGR shape:", bgr_image.shape)

    return bgr_image


ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en"
)
def extract_text(image): # we get pixel values of the img &text along with the confidence scr
    print("Type:", type(image))
    print("Shape:", image.shape)
    print("Dtype:", image.dtype)

    result = ocr.ocr(image)

    return result

def get_plain_text(ocr_result):
    extracted_text = []

    for line in ocr_result[0]:
        text = line[1][0]
        extracted_text.append(text)

    return "\n".join(extracted_text)