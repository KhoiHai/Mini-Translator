from source.models.OCR.ocr import OCRResult
import easyocr

class EasyOCR:
    """
    OCR model implementation using EasyOCR.

    Attributes:
        name: Name of the OCR backend.
        languages: Languages supported by EasyOCR.
        gpu: Whether to run EasyOCR on GPU.
    """

    name = "easyocr"

    def __init__(self, languages: list[str] | None = None, gpu: bool = False):
        if languages is None:
            languages = ["vi", "en"]

        self.languages = languages
        self.gpu = gpu

        # EasyOCR reader is loaded lazily.
        self._reader = None

    def _load_model(self):
        if self._reader is None:

            self._reader = easyocr.Reader(
                self.languages,
                gpu=self.gpu,
            )

    def recognize(self, image_path: str) -> list[OCRResult]:
        self._load_model()
        outputs: list[OCRResult] = []

        # Run actual EasyOCR inference.
        results = self._reader.readtext(
            image_path
        )
        
        for _, text, confidence in results:
            text = str(text).strip()

            if not text:
                continue

            outputs.append(
                OCRResult(
                    text=text,
                    confidence=float(confidence),
                )
            )
        return outputs