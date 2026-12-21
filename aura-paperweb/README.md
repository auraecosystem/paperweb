# AURA.PAPERWEB

AURA.PAPERWEB is the intelligence-web documentation and discovery site for the AURA ecosystem. It lives in this subdirectory so the existing M5Cardputer PaperWeb browser at the repository root remains untouched.

## Run locally

Requirements: Python 3.12.

```bash
cd aura-paperweb
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Open the local URL printed by FastHTML when the server starts.

## Website routes

| Route | Purpose |
| --- | --- |
| `/` | Landing page and ecosystem entry point |
| `/explore` | Documentation discovery |
| `/extensions` | Extension namespace catalogue |
| `/sheets` | Workbook sheet-concept explorer |
| `/search?q=...` | Local search across generated Markdown pages |
| `/docs/index` | Documentation home |
| `/docs/{section}/{slug}` | Generated reference pages |
| `/api/catalog` | JSON catalogue |
| `/health` | Health check |

## Validation

From this directory:

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs the same checks for pull requests.

## Scope and accuracy

The application currently renders documentation, searches its local catalogue, and serves read-only JSON endpoints. Extension namespaces and workbook sheets are documented concepts unless linked implementation evidence says otherwise. It does not execute XLSL functions, run quantum circuits, train models, or ingest the external Parquet dataset.

Dataset counts and workbook sheet totals in the source brief contain discrepancies; those are called out in the reference pages rather than silently reconciled.

## Deployment

No hosting provider, production secrets, custom domain, or deployment pipeline is configured by this change. Deploy the Python application on a host that supports its FastHTML/ASGI runtime, set the host's required bind/port configuration, and configure its health check to use `/health`. Keep deployment credentials in the hosting platform's secret manager.

## Project boundary

Do not replace or relocate the root-level PaperWeb v1.3.0 firmware/browser project. This web application is an isolated documentation subproject.
