from source.models.OCR import EasyOCR

def create_ocr_model(name: str, **kwargs):
    if name.lower() == "easyocr":
        return EasyOCR(**kwargs)

    raise ValueError(
        f"Unsupported OCR model: {name}"
    )