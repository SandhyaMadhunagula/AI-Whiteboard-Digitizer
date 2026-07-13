from fastapi import APIRouter, UploadFile, File

from app.services.ocr_service import (
    save_uploaded_file,
    preprocess_image,
    extract_text,
    get_plain_text,
)

router = APIRouter()


@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    saved_path = save_uploaded_file(file)

    preprocessed_image = preprocess_image(saved_path)

    ocr_result = extract_text(preprocessed_image)

    extracted_text = get_plain_text(ocr_result)

    return {
        "message": "OCR completed successfully",
        "filename": file.filename,
        "text": extracted_text,
    }