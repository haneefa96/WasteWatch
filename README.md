# WasteWatch

Citizen-powered AI waste reporting and municipal intelligence platform for Mangaluru.

## Current scope
A citizen can submit a waste photograph, attach a location using device GPS or manual map selection, and create a report. The backend stores report metadata and image files. A pretrained waste-detection model will be integrated behind a replaceable inference service. Administrators will review reports and use map/analytics views.

> This repository is an initial skeleton, not a finished application. AI inference, authentication, map UI, PostGIS queries, moderation workflows, and production deployment still need implementation and testing.

## Proposed stack
- Frontend: React + TypeScript + Vite
- Backend: Python 3.11+ + FastAPI
- Database: PostgreSQL + PostGIS
- Image storage: local development storage; object storage for production
- Maps: Leaflet + OpenStreetMap
- AI: compatible pretrained waste/litter detection model (model weights are not included)

## Repository layout
```text
wastewatch/
├── backend/
├── frontend/
├── docs/
├── data/
├── infra/
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites
- Python 3.11+
- Node.js 20+
- npm
- Docker Desktop with Docker Compose (recommended for PostgreSQL/PostGIS)

## Quick start

### 1. Configure environment
Copy `.env.example` to `.env` in the repository root. Do not commit `.env`.

### 2. Start database
```bash
docker compose -f infra/docker-compose.yml up -d db
```

### 3. Start backend
PowerShell:
```powershell
cd backend
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
macOS/Linux:
```bash
cd backend
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
API docs: http://127.0.0.1:8000/docs

### 4. Start frontend
Open another terminal:
```bash
cd frontend
npm install
npm run dev
```
Vite normally serves http://localhost:5173.

## Initial API endpoints
- `GET /api/health` — health check
- `POST /api/reports` — create report using multipart form data:
  - `image`: image file
  - `latitude`: decimal latitude
  - `longitude`: decimal longitude
  - `location_method`: `GPS` or `MANUAL`
  - `description`: optional text
- `GET /api/reports` — list reports

The initial backend stores images under `backend/uploads/` and report metadata in memory. This is deliberately temporary; connect SQLAlchemy/PostGIS before treating data as persistent.

## Team working agreements
1. Agree API contracts in `docs/API_CONTRACT.md` before parallel development.
2. Each person owns their assigned folders. Shared files require a pull request and team review.
3. Do not rename API fields, routes, or shared types without informing all teammates.
4. Frontend must call the backend using `VITE_API_BASE_URL`; never hardcode localhost in components.
5. Backend must enable CORS for the exact frontend development origin.
6. Use `.env.example` for variable names; share secret values securely, never through Git.
7. Merge small changes frequently. Pull and run tests before starting a new task.
8. Keep mocked data clearly labelled. Never present mock reports as real municipal data.

## Definition of done
- A citizen can upload a valid image and provide GPS or manually selected coordinates.
- The report is saved persistently in PostgreSQL/PostGIS.
- AI response is clearly distinguished from a verified municipal finding.
- Admin can review and update report status with role-based access.
- Map displays report coordinates accurately.
- Tests cover validation, API contracts, and main user flow.
- Deployment uses HTTPS, secure secrets, persistent database and object storage.

## Important safeguards
- Ask for location permission only when needed and explain why.
- Provide manual location entry if GPS is denied/unavailable.
- Do not infer an exact location from image contents.
- Strip unnecessary EXIF metadata before public display; do not expose citizen identity or private metadata.
- Validate MIME type, file extension, file size and image content.
- Add rate limiting, duplicate-report handling and admin authentication before public launch.
- Use only properly licensed model weights and datasets; document the model and its limitations.
