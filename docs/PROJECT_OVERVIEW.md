# WasteWatch – project overview

## Problem
Municipal collection systems can record vehicle trips and collection activity, but operational records alone may not describe the visible condition of a street at a particular place and time. Citizens also need a straightforward way to report waste accumulation with useful location information.

## Proposed solution
WasteWatch lets a citizen submit a photograph, attach a location using device GPS or manual map selection, and create a geotagged report. A pretrained computer-vision model can identify visible litter/waste categories where supported. An administrator reviews the report and uses a map and analytics dashboard alongside available municipal collection records.

## Scope boundary
WasteWatch complements, rather than replaces, existing municipal GPS, QR and collection systems. It does not claim to dispatch trucks, prove that a report is true, or predict future hotspots without further data and integrations.

## Feasibility
- Technical: feasible with React, FastAPI, PostgreSQL/PostGIS, Leaflet and a compatible pretrained model.
- Data: 12 local images are suitable for early demonstrations and qualitative testing, not robust model training or citywide performance claims.
- Operational: citizen reporting and admin review can be prototyped without direct MCC system integration.
- Financial: open-source components can support a low-cost prototype; hosting, storage, maps/geocoding and inference may incur costs at scale.
- Legal/privacy: location consent, image privacy, retention, model/dataset licences and municipal permissions must be addressed.

## Success measures
Track report submission success, location completeness, detection precision/recall on a labelled test set, duplicate rate, review time, report resolution rate and map accuracy. Establish a labelled evaluation set before making accuracy claims.
