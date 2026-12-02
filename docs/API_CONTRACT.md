# API contract (initial agreement)

Base URL in development: `http://127.0.0.1:8000/api`

## POST /reports
Content-Type: `multipart/form-data`

Fields:
- `image`: required image file (JPEG/PNG/WebP; max size configured by backend)
- `latitude`: required decimal coordinate
- `longitude`: required decimal coordinate
- `location_method`: required enum `GPS` or `MANUAL`
- `description`: optional string

Success response (shape to preserve):
```json
{
  "report_id": "uuid",
  "status": "PENDING",
  "image_url": "/uploads/example.jpg",
  "latitude": 12.9,
  "longitude": 74.8,
  "location_method": "GPS",
  "detection": {
    "status": "NOT_CONFIGURED",
    "detections": []
  },
  "reported_at": "ISO-8601 timestamp"
}
```

## GET /reports
Returns a list using the same report object shape.

## GET /health
Returns `{ "status": "ok" }`.

## Shared rules
- Coordinates are decimal degrees; latitude range -90..90, longitude -180..180.
- `location_method` values are exactly `GPS` and `MANUAL`.
- Report status values planned: `PENDING`, `UNDER_REVIEW`, `VERIFIED`, `REJECTED`, `RESOLVED`.
- AI output is advisory and does not automatically verify a report.
- Breaking API changes require agreement from frontend and backend owners and an update to this file.
