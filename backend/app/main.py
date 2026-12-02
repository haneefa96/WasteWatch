from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone
import os

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

APP_DIR = Path(__file__).resolve().parent
BACKEND_DIR = APP_DIR.parent
UPLOAD_DIR = Path(os.getenv("UPLOAD_DIR", str(BACKEND_DIR / "uploads")))
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "10"))
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}

app = FastAPI(title="WasteWatch API", version="0.1.0")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")

# Temporary in-memory store for the scaffold. Replace with PostgreSQL/PostGIS.
REPORTS = []


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "wastewatch-api"}


@app.post("/api/reports")
async def create_report(
    image: UploadFile = File(...),
    latitude: float = Form(...),
    longitude: float = Form(...),
    location_method: str = Form(...),
    description: str = Form(""),
):
    if not -90 <= latitude <= 90:
        raise HTTPException(status_code=422, detail="Latitude must be between -90 and 90.")
    if not -180 <= longitude <= 180:
        raise HTTPException(status_code=422, detail="Longitude must be between -180 and 180.")
    if location_method not in {"GPS", "MANUAL"}:
        raise HTTPException(status_code=422, detail="location_method must be GPS or MANUAL.")
    if image.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail="Upload a JPEG, PNG or WebP image.")

    content = await image.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded image is empty.")
    if len(content) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(status_code=413, detail=f"Image exceeds {MAX_UPLOAD_MB} MB.")

    suffix = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}[image.content_type]
    filename = f"{uuid4().hex}{suffix}"
    (UPLOAD_DIR / filename).write_bytes(content)

    report = {
        "report_id": str(uuid4()),
        "status": "PENDING",
        "image_url": f"/uploads/{filename}",
        "latitude": latitude,
        "longitude": longitude,
        "location_method": location_method,
        "description": description,
        "detection": {"status": "NOT_CONFIGURED", "detections": []},
        "reported_at": datetime.now(timezone.utc).isoformat(),
    }
    REPORTS.append(report)
    return report


@app.get("/api/reports")
def list_reports():
    return REPORTS
