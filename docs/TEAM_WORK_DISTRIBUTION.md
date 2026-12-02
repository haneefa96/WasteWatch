# Team ownership (4 people)

- **Person 1 – Citizen frontend:** image capture/upload, preview, GPS permission, manual map pin, citizen report form. Owns `frontend/src/components/report/`, `frontend/src/components/map/LocationPicker` and citizen pages.
- **Person 2 – Backend/database/integration owner:** FastAPI routes, schemas, PostgreSQL/PostGIS, storage, status endpoints, CORS and API contract. Owns `backend/app/` and `docs/API_CONTRACT.md`.
- **Person 3 – AI/data:** pretrained model selection/licence review, detector adapter, evaluation, municipal data profiling and analytics. Owns `backend/app/services/detector.py` and `data/`.
- **Person 4 – Admin frontend/QA:** admin list/detail/map/status UI, filters, end-to-end test plan and docs. Owns admin pages/components and integration QA.

Freeze API field names before parallel work. Use short-lived feature branches and small pull requests. Only one person should edit shared entry-point/schema files at a time. See the technical architecture DOCX for detailed individual and overall checklists.
