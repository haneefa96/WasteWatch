"""Replaceable AI inference boundary.

Do not claim detections until a compatible, licensed model is selected,
configured and evaluated on a labelled test set.
"""

def detect_waste(image_path: str) -> dict:
    return {
        "status": "NOT_CONFIGURED",
        "model": None,
        "detections": [],
        "message": "Waste detection model has not been configured."
    }
