from fastapi import FastAPI
from app.routes.ocr_routes import router as ocr_router

app = FastAPI(
    title="NoteLens AI",
    description="Convert handwritten notes into digital text using OCR.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NoteLens AI!"
    }


app.include_router(
    ocr_router,
    prefix="/ocr",
    tags=["OCR"]
)