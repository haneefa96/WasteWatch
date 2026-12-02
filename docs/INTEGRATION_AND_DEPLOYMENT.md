# Integration and deployment quick guide

1. Freeze `API_CONTRACT.md` and shared report fields.
2. Merge health and report create/list API first.
3. Connect citizen form using `VITE_API_BASE_URL`.
4. Add PostgreSQL/PostGIS persistence and migrations.
5. Integrate GPS and manual map selection.
6. Add AI behind a stable detector interface; preserve explicit `NOT_CONFIGURED` state until weights are selected.
7. Connect admin list/map/status UI.
8. Run citizen submit → persisted report → admin review/status end-to-end test.

## Deployment
- Frontend: Vercel/Netlify or equivalent.
- Backend: Python-capable host.
- Database: managed PostgreSQL with PostGIS.
- Images: persistent object storage, not ephemeral local disk.
- Set production `VITE_API_BASE_URL`, `DATABASE_URL`, `FRONTEND_ORIGIN` and storage/model secrets in hosting environment settings.
- Configure exact CORS origin, HTTPS, health checks, backups and logs.
- Test image upload, GPS (HTTPS), manual pin, inference, moderation and persistence after deployment.

See `WasteWatch_Technical_Architecture_Team_and_Deployment.docx` for the full checklist.
