# AURA.PAPERWEB

AURA.PAPERWEB is the intelligence-web documentation layer for the AURA ecosystem. It is isolated here to preserve the existing M5Cardputer PaperWeb browser at repository root.

This subproject contains the FastHTML scientific discovery portal, research and workbook catalogues, generated documentation pages, educational quantum-circuit prototype, and tests.

## Companion service

The separate [auraecosystem/Aura.paperweb](https://github.com/auraecosystem/Aura.paperweb) repository provides the FastHTML API, XLSL v0.1 structural validator, bounded XLSX-to-XLSL import, and read-only XLSL inspection endpoints. The portal and service are intentionally separate; their API contract, configuration requirements, maturity labels, and security boundaries are described in [the service integration guide](docs/service-integration.md).

## Run

See the application source and its requirements in this directory. The service base URL is deployment-specific and must be configured explicitly before enabling API-backed portal actions.
