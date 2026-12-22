"""Expanded research-domain pages for AURA.PAPERWEB.

These pages are discovery and documentation surfaces. They do not claim that
the listed scientific engines, datasets, or clinical workflows are deployed.
"""
from fasthtml.common import *
from content import CATALOG

DOMAIN_PAGES = {
    "mathematics": {
        "title": "Mathematics",
        "summary": "Pure, further, applied, and advanced mathematics for formal reasoning and scientific computation.",
        "scope": ["Algebra, calculus, linear algebra, matrices, eigenvalues, tensors, and partial differential equations.",
                  "Definitions, assumptions, units, derivations, numerical methods, and proof references.",
                  "Links to workbook sheets Pure_Mathematics, Further_Mathematics, and Advanced_Mathematics."],
        "sheets": ["Pure_Mathematics", "Further_Mathematics", "Advanced_Mathematics", "Reasoning_Logic"],
        "docs": ["/docs/sheets/pure-mathematics", "/docs/sheets/further-mathematics", "/docs/sheets/advanced-mathematics"],
        "boundary": "The portal documents mathematical research structures. It does not currently provide a symbolic algebra or theorem-proving engine."
    },
    "physics": {
        "title": "Physics",
        "summary": "Applied physics, theoretical models, experimental parameters, and reproducible simulation records.",
        "scope": ["Mechanics, thermodynamics, electromagnetism, and quantum experiment parameters.",
                  "Governing equations, initial conditions, solver versions, uncertainty, and measurement provenance.",
                  "Simulation scenarios must distinguish hypothetical models from measured physical results."],
        "sheets": ["Applied_Physics", "Physics_Experiments", "Simulation_Problems", "Simulation_Scenarios"],
        "docs": ["/docs/sheets/applied-physics", "/docs/sheets/physics-experiments", "/docs/formats/xsim"],
        "boundary": "A documented model is not experimental confirmation. The portal does not run validated physics solvers."
    },
    "medical": {
        "title": "Medical & Healthcare Research",
        "summary": "A governed research catalogue for healthcare analytics, clinical study metadata, survival analysis, and population-level evidence.",
        "scope": ["Survival curves, hazard ratios, cohort definitions, missingness, and statistical assumptions.",
                  "Clinical-trial metadata and outcome references with privacy, consent, access, and retention controls.",
                  "Research records require domain-expert review and must not be presented as diagnosis or treatment recommendations."],
        "sheets": ["LifespanData", "Clinical_Trials", "Healthcare_Analytics", "Ethics_Notes", "Economics"],
        "docs": ["/docs/sheets/lifespan-data", "/docs/sheets/clinical-trials", "/docs/sheets/healthcare-analytics", "/docs/system/data-governance"],
        "boundary": "This is research documentation, not a medical device, clinical decision-support system, or source of personal medical advice. No patient dataset is bundled."
    },
    "biology": {
        "title": "Biology & Genomics",
        "summary": "Biological research structures for genomic annotations, variants, epigenetic factors, and governed data analysis.",
        "scope": ["Genomic identifiers, variant references, functional annotations, and epigenetic metadata.",
                  "Data provenance, reference genome/build, coordinate conventions, and quality-control records.",
                  "Privacy safeguards for human-derived or person-linked genomic information."],
        "sheets": ["Genomic", "Genomics_Deep", "Healthcare_Analytics", "Ethics_Notes"],
        "docs": ["/docs/sheets/genomic", "/docs/sheets/genomics-deep", "/docs/system/data-governance"],
        "boundary": "No genomic sequence corpus or validated variant interpretation engine is provided by this website."
    },
    "chemistry": {
        "title": "Chemistry",
        "summary": "A planned research area for chemical structures, reaction records, molecular properties, and computational chemistry references.",
        "scope": ["Reaction identifiers, reactants, products, stoichiometry, and reaction conditions.",
                  "Molecular structure references, units, provenance, and computational method metadata.",
                  "Safety, environmental, and regulatory context for laboratory records."],
        "sheets": ["Applied_Physics", "Simulation_Problems", "Simulation_Scenarios", "Ethics_Notes"],
        "docs": ["/docs/system/pipelines", "/docs/system/data-governance"],
        "boundary": "Chemistry is a documented research domain in this portal; no molecular simulation or laboratory execution engine is currently implemented."
    },
    "quantum": {
        "title": "Quantum Computing",
        "summary": "Quantum-state representations, circuit concepts, entanglement, teleportation protocols, and simulator interoperability.",
        "scope": ["Qubits, state amplitudes, normalization, entanglement, measurement, and noise-model metadata.",
                  "H, X, Y, Z, CNOT, and Toffoli gate concepts.",
                  "Qiskit, Cirq, and Rigetti are integration targets, not services bundled into this portal."],
        "sheets": ["Quantum_Input", "Quantum_Optimization", "Quantum_Results", "Teleportation_Simulation"],
        "docs": ["/docs/formats/xqsl", "/docs/formats/xsim", "/docs/research/quantum-paper"],
        "boundary": "The browser circuit workbench is an educational client-side prototype. GPU execution and quantum hardware connectivity are not verified."
    }
}

MODEL_TASK_CATEGORIES = {
    "Language": ["sentence-similarity", "text-generation", "fill-mask", "text-classification",
                 "table-question-answering", "feature-extraction", "token-classification",
                 "translation", "summarization", "question-answering"],
    "Audio": ["text-to-speech", "automatic-speech-recognition", "audio-classification", "audio-to-audio"],
    "Vision": ["image-to-3d", "image-to-text", "unconditional-image-generation",
               "object-detection", "video-classification", "depth-estimation"],
    "Specialist": ["reinforcement-learning", "science", "medical", "chemistry", "biology", "quantum"]
}

def register_domain_routes(rt, page, cards):
    CATALOG["research_domains"] = [
        {"slug": slug, "title": item["title"], "summary": item["summary"], "status": "documentation"}
        for slug, item in DOMAIN_PAGES.items()
    ]
    CATALOG["model_task_categories"] = MODEL_TASK_CATEGORIES
    CATALOG["project_metadata"] = {
        "pretty_name": "Xlslpaper / AURA.PAPERWEB",
        "project": "Aura File Ecosystem — v0.1",
        "author": "Seriki Yakub",
        "year": 2025,
        "language": ["eng"],
        "dataset_license": "creativeml-openrail-m",
        "paper_type": "scientific_paper",
        "model_parameter_band": "100B < n < 1T (proposed tag; verify each model independently)",
        "dataset_tags": ["aura", "serai", "quantumide", "science", "code", "medical",
                         "chemistry", "biology", "synthetic", "agent", "not-for-all-audiences"],
        "related_projects": ["Aura", "Serai", "QuantumIDE"],
        "dataset_status": "external-source-not-ingested",
    }

    @rt("/science")
    def science_index():
        entries = [
            {"title": item["title"], "description": item["summary"],
             "href": "/science/" + slug, "kicker": "RESEARCH DOMAIN",
             "status": "Documentation"}
            for slug, item in DOMAIN_PAGES.items()
        ]
        return page("Scientific domains",
                    H1("Scientific research domains"),
                    P("Explore the disciplines connected to the Aura workbook and research ecosystem. Each domain page identifies relevant workbook sheets, documentation, and current implementation boundaries.", cls="lead"),
                    cards(entries),
                    Div(H2("Research integrity"),
                        P("Scientific content must retain source provenance, units, assumptions, uncertainty, and reproducibility metadata. Medical and genomic material requires additional privacy and expert-review safeguards."),
                        cls="notice"))

    @rt("/science/{domain}")
    def science_domain(domain: str):
        item = DOMAIN_PAGES.get(domain)
        if not item:
            return page("Research domain not found", H1("Domain not found"),
                        A("Browse scientific domains", href="/science", cls="btn"))
        sheet_cards = [
            {"title": name, "description": "Workbook concept documented in the Aura sheet registry.",
             "href": "/sheets", "kicker": "WORKBOOK SHEET", "status": "Source workbook unverified"}
            for name in item["sheets"]
        ]
        doc_links = Div(H3("Related documentation"),
                        *[P(A(url.rsplit("/", 1)[-1].replace("-", " ").title(), href=url)) for url in item["docs"]],
                        cls="panel")
        return page(item["title"], H1(item["title"]),
                    P(item["summary"], cls="lead"),
                    Div(H2("Research scope"), *[P("• " + point) for point in item["scope"]], cls="band"),
                    H2("Related workbook sheets"), cards(sheet_cards),
                    doc_links,
                    Div(H3("Implementation boundary"), P(item["boundary"]), cls="notice"),
                    A("Back to all scientific domains", href="/science"))

    @rt("/notebooks")
    def notebooks():
        return page("Research notebooks",
                    H1("Research notebooks"),
                    P("A home for reproducible computational notebooks connected to Aura workbooks, datasets, and scientific papers.", cls="lead"),
                    cards([
                        {"title": "Exploration notebook", "description": "The proposed notebooks/exploration.ipynb workflow for data inspection and visualization.", "href": "/docs/system/pipelines", "kicker": "PLANNED NOTEBOOK", "status": "Notebook file not present"},
                        {"title": "Mathematics experiments", "description": "Derivations, numerical experiments, and validation records.", "href": "/science/mathematics", "kicker": "MATHEMATICS"},
                        {"title": "Physics simulations", "description": "Initial conditions, equations, solver metadata, and uncertainty.", "href": "/science/physics", "kicker": "PHYSICS"},
                        {"title": "Quantum experiments", "description": "Circuit definitions, state-vector examples, and reproducible JSON records.", "href": "/playground", "kicker": "QUANTUM", "status": "Educational prototype"}
                    ]),
                    Div(H2("Notebook execution status"),
                        P("This Paperweb application does not currently host Jupyter kernels or execute uploaded notebooks. Notebook execution should be isolated, resource-limited, network-restricted by default, and approval-gated for external side effects."),
                        cls="notice"))

    @rt("/datasets")
    def datasets():
        return page("Datasets",
                    H1("Research datasets"),
                    P("Dataset discovery with source attribution, schema notes, validation status, and reproducible ingestion guidance.", cls="lead"),
                    Div(H2("Aura the Auracle"),
                        P(A("Edge-Agent-Reasoning-WebSearch-260K", href="https://huggingface.co/datasets/yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K")),
                        P("The project brief reports inconsistent example totals (263,098 in metadata versus 260,293 in narrative text). The dataset is not ingested or independently validated by this website."),
                        Pre("hf download yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K --repo-type=dataset"),
                        P(A("Read dataset methodology", href="/docs/datasets/aura-the-auracle")),
                        cls="panel"),
                    Div(H2("Dataset intake checklist"),
                        P("Pin the upstream revision; inspect licence and usage restrictions; validate shard inventory and schema; recompute row and token counts; check duplicates, nulls, sensitive content, and quality; record checksums and ingestion code version."),
                        cls="notice"))

    @rt("/gallery")
    def gallery():
        assets = [
            ("Aura project visual 1", "https://github.com/user-attachments/assets/52ab2b56-b0b6-4a26-9871-6c3cf8cb53a7"),
            ("Aura project visual 2", "https://github.com/user-attachments/assets/9853e362-7677-45d2-9a1b-a75437e07486"),
            ("Aura project visual 3", "https://github.com/user-attachments/assets/a7b76ddc-6a1f-466b-9beb-e34224d76e74")
        ]
        tiles = []
        for label, url in assets:
            tiles.append(Div(Img(src=url, alt=label, loading="lazy",
                                 style="width:100%;height:auto;display:block;border-radius:12px;"),
                             P(label), A("Open original asset", href=url), cls="panel"))
        return page("Visual research library",
                    H1("Aura visual research library"),
                    P("Project visuals supplied with the Aura File Ecosystem brief. Captions are intentionally neutral until each asset is inspected and assigned authoritative metadata.", cls="lead"),
                    Div(*tiles, cls="grid"),
                    Div(P("The linked aura_diadram.html resource is an HTML document rather than a verified raster image; it should be rendered or inspected as a document before being used as an image asset."), cls="notice"))

    @rt("/api")
    def api_docs():
        return page("Developer API",
                    H1("AURA.PAPERWEB API"),
                    P("The current application exposes a small read-only catalogue API and a health endpoint.", cls="lead"),
                    Div(H3("GET /api/catalog"), P("Returns the current project, extension, workbook sheet, dataset, paper, research-domain, and model-task catalogues."),
                        Pre("curl http://localhost:5001/api/catalog"), cls="panel"),
                    Div(H3("GET /health"), P("Returns service health and the catalogue version."),
                        Pre("curl http://localhost:5001/health"), cls="panel"),
                    Div(H3("Future API scope"), P("Versioned workbook import/export, paper metadata, dataset manifests, simulation jobs, and quantum execution are planned interfaces, not currently implemented endpoints."), cls="notice"))
