# Service integration guide

AURA.PAPERWEB is split across two repositories so that the existing Paperweb firmware/browser project and the research portal remain independently maintainable.

- **Portal and discovery UI:** this repository, `aura-paperweb/` in [auraecosystem/Paperweb](https://github.com/auraecosystem/Paperweb).
- **Workbook utility/API service:** [auraecosystem/Aura.paperweb](https://github.com/auraecosystem/Aura.paperweb).

The service repository owns the FastHTML API, XLSL v0.1 package validation, bounded XLSX-to-XLSL conversion, and read-only workbook inspection. The portal owns the research library, documentation, format/sheet catalogues, and browser-side educational quantum workbench.

## API surface

The service currently documents these endpoints:

| Endpoint | Method | Contract |
|---|---|---|
| `/api/health` | GET | Health and implemented-capability flags |
| `/api/catalog` | GET | Catalogue records |
| `/api/search?q=...` | GET | Deterministic catalogue search |
| `/api/workbooks/import` | POST | Multipart `workbook` XLSX upload; returns XLSL package |
| `/api/workbooks/inspect` | POST | Multipart `workbook` XLSL upload; returns bounded sheet previews |

The service base URL is deployment-specific. Do not assume a production hostname. A future portal integration should read it from explicit deployment configuration and should show a clear unavailable state when the service cannot be reached.

## Required client behavior

- Check `/api/health` before presenting service-backed actions as available.
- Use `/api/catalog` and `/api/search` for service-backed catalogue data when configured.
- Preserve the API's maturity/status fields; do not promote a documented concept to an implemented feature.
- Display workbook preview values as text, never as HTML.
- Handle request failures, invalid packages, unsupported extensions, and size-limit responses.
- Keep the browser quantum workbench labelled as an educational client-side prototype, not a quantum hardware service.

## Format and safety boundaries

XLSL is an Aura application-level format proposal, not a native Microsoft Excel format. The XLSX adapter is bounded and not lossless. Workbook inspection is read-only; formulas, macros, scripts, and extension code are not executed.

The canonical source workbook has not yet been confirmed. Sheet catalogue records remain specification-derived until a canonical artifact is verified. External datasets remain un-ingested until a revision is pinned and its contents are independently validated.

Clinical, genomic, lifespan, and other person-linked research data must not be uploaded or exposed without appropriate privacy, consent, access-control, retention, and ethics safeguards.

## Repository preservation

The portal stays under `aura-paperweb/`. Do not move, replace, or rewrite the Paperweb root M5Cardputer browser/firmware project as part of this integration. Coordinate API changes through versioned contracts and reviewable pull requests.
