from dataclasses import dataclass
from typing import Protocol

@dataclass
class OCRResult:
    """
    Represent one text recognized from an image.

    Attributes:
        text: Text recognized by the OCR model.
        confidence: Recognition confidence in the range [0, 1].
    """

    text: str
    confidence: float


class OCRModel(Protocol):
    """
    Common interface for OCR models.

    Every OCR model must provide:
        - name
        - recognize()
    """

    name: str

    def recognize(self, image_path: str) -> list[OCRResult]:
        ...