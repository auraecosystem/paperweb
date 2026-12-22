"""AURA.PAPERWEB catalogue and generated reference pages."""
EXTENSIONS = [
('.xlmath','xlmath','Mathematics engine and computational logic: algebra, calculus, matrices, tensors, numerical methods, and symbolic expressions.'),
('.xlcode','xlcode','Code analytics, static analysis, transformation planning, and language-aware workflows for JavaScript, Python, Go, and Rust.'),
('.xldata','xldata','Data import, schema inspection, cleaning, joins, aggregation, and export for CSV, JSON, Parquet, SQL, and dataframes.'),
('.xlflow','xlflow','Multi-step workflow composition, dependency ordering, retries, fallbacks, and orchestration.'),
('.xlviz','xlviz','Scientific charts, dashboards, plotting configuration, and reproducible figures.'),
('.xlweb','xlweb','Web retrieval, source references, HTTP resources, and external knowledge integration.'),
('.xlaudio','xlaudio','Audio classification, speech recognition, text-to-speech, generation, and transformation.'),
('.xlai','xlai','AI model integration, context, agent orchestration, retrieval, tool-use planning, and inference.'),
('.xqsl','xqsl','Quantum spreadsheet concepts for qubits, entanglement, teleportation experiments, and noise models.'),
('.xsim','xsim','Simulation workflows for inputs, equations, solvers, outputs, and error margins.'),
('.xrls','xrls','Structured reasoning records for premises, operators, conclusions, evidence, and validation.'),
('.xai','xai','AI-enhanced spreadsheet metadata and reproducibility records; distinct from .xlai.')
]
SHEETS = [
('Overview','Core','Workbook purpose, version, ownership, navigation, and high-level metadata.'),
('Data','Core','Shared source data and normalized records used by connected workflows.'),
('AI_Input','AI','Curated input records and feature references for model workflows.'),
('Quantum_Input','Quantum','Quantum circuit and experiment inputs, parameters, and initial states.'),
('Results','Core','Outputs and references from completed analyses and experiments.'),
('LifespanData','Healthcare','Longitudinal lifespan and cohort observations for governed research.'),
('AI_Modeling','AI','Model configuration, feature definitions, targets, splits, and evaluation references.'),
('Quantum_Optimization','Quantum','Optimization problem definitions and quantum or hybrid solver references.'),
('Environment_Factors','Environment','Environmental covariates and scenario descriptors.'),
('Clinical_Trials','Healthcare','Clinical study metadata and outcomes with privacy and ethics controls.'),
('Genomic','Biology','Genomic annotations and variant references for research workflows.'),
('AI_Pipeline_Config','AI','Pipeline configuration, model versions, parameters, and reproducibility metadata.'),
('Quantum_Results','Quantum','Quantum experiment outputs, backend metadata, and measurement summaries.'),
('Teleportation_Simulation','Quantum','Quantum teleportation protocol records, state-transfer assumptions, circuit steps, and outcome validation.'),
('AI_Quantum_Workflows','AI & Quantum','Linked AI-assisted quantum experiment plans, model references, circuit inputs, and reproducibility metadata.'),
('Pure_Mathematics','STEM','Definitions, identities, proofs, and pure mathematics problems.'),
('Further_Mathematics','STEM','Advanced topics including calculus, algebra, matrices, and differential equations.'),
('Applied_Physics','STEM','Physical models, constants, governing equations, and measured quantities.'),
('Reasoning_Logic','Reasoning','Premises, formal operators, inference steps, and consistency checks.'),
('Simulation_Problems','Simulation','Simulation cases, initial conditions, solver settings, and expected outputs.'),
('Ethics_Notes','Governance','Privacy, consent, bias, fairness, safety, and research ethics decisions.'),
('Economics','Governance','Costs, budgets, resource allocation, projected savings, and economic assumptions.'),
('Simulation_Scenarios','Simulation','What-if scenarios with parameter sets, assumptions, and outcome references.'),
('Visualization_Config','Visualization','Chart types, axes, thresholds, units, palettes, and publication settings.'),
('Collaboration_Log','Governance','Contributors, change records, timestamps, approvals, and version history.'),
('Deployment','Operations','Runtime configuration references, service endpoints, and deployment notes.'),
('Advanced_Mathematics','STEM','Tensors, eigenvalues, partial differential equations, and advanced applied formulas.'),
('Physics_Experiments','STEM','Mechanics, thermodynamics, electromagnetism, and quantum experiment parameters.'),
('Reasoning_Problems','Reasoning','Logic puzzles, hypotheses, formal deductions, and experimental design.'),
('Genomics_Deep','Biology','Deep genomic analysis concepts, variants, functional effects, and epigenetic annotations.'),
('Healthcare_Analytics','Healthcare','Cohort summaries, survival analysis, hazard ratios, and population-level analytics.'),
('Environment_Scenarios','Environment','Climate, pollution, lifestyle, and external stressor scenarios.'),
('AI_Results_Log','AI','Model outputs, evaluation metrics, run identifiers, and reproducibility references.')
]
def make_slug(value):
    return value.lower().replace('_','-').replace('.','')
CATALOG = {
 'version':'0.1.0',
 'project':{'name':'AURA.PAPERWEB','title':'The intelligence web','author':'Seriki Yakub','license':'MIT','status':'documentation-prototype'},
 'extensions':[{'name':n,'slug':s,'namespace':n,'purpose':p,'status':'documented-design'} for n,s,p in EXTENSIONS],
 'sheets':[{'name':n,'slug':make_slug(n),'group':g,'purpose':p,'status':'documented-design'} for n,g,p in SHEETS],
 'functions':[{'name':'SUM_RANGE','namespace':'.xlmath','signature':'SUM_RANGE(range)','purpose':'Adds numeric values in a continuous cell range.','status':'specification-example','note':'Supplied as an example; implementation in a workbook engine has not been verified.'}],
 'dataset':{'name':'Aura the Auracle','id':'yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K','url':'https://huggingface.co/datasets/yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K','config':'xlsl','file_pattern':'edge_reasoning_train_*.parquet','reported_metadata_examples':263098,'reported_metadata_bytes':712900000,'reported_narrative_examples':260293,'reported_narrative_tokens':692100000,'reported_compute_tokens':1470000000,'schema':[{'name':'batch_index_id','type':'int64'},{'name':'role','type':'string'},{'name':'industry','type':'string'},{'name':'os','type':'string'},{'name':'user_prompt','type':'string'},{'name':'agent_reasoning','type':'string'}],'status':'external-source-not-ingested'}
}
DOCS = {
'index':"""# AURA.PAPERWEB

> The intelligence web — a readable, searchable, connected map of the AURA universe.

AURA.PAPERWEB is the documentation and discovery layer for the AURA File Ecosystem. It indexes file formats, workbook sheets, extension namespaces, functions, datasets, research notes, and developer workflows.

## Explore
- [Extension library](/extensions)
- [Workbook explorer](/sheets)
- [Engine architecture](/docs/system/engines)
- [XLSL format](/docs/system/xlsl)
- [Pipelines](/docs/system/pipelines)
- [Dataset: Aura the Auracle](/docs/datasets/aura-the-auracle)

## Maturity vocabulary
| Status | Meaning |
|---|---|
| Implemented here | Present and exercised in this Paperweb application. |
| Documented design | Defined in docs/catalogue; runtime implementation not established. |
| Specification example | Illustrative signature, not proof of executable code. |
| External source not ingested | Linked externally; payload not mirrored or validated here. |
| Proposed | Future capability requiring design and implementation. |

Discoverability must not be confused with execution. Executable capabilities must link to source code, versioned tests, and reproducible evidence.
""",
'system/engines':"""# Engine architecture

AURA describes file formats and extension namespaces that can coordinate domain-specific computation. Paperweb documents the intended architecture and exposes the catalogue; it does not implement every engine.

## Interpretation → planning → execution → validation
1. Interpretation identifies file type, namespace, intent, inputs, and constraints.
2. Planning builds a dependency graph and selects candidate engines.
3. Execution dispatches only to an installed, authorized, version-compatible handler.
4. Validation checks schemas, units, invariants, provenance, outputs, and error bounds.
5. Publication records results, versions, sources, and reproducibility metadata.

Prefer explicit namespace declarations over guessing from filenames. Reject unknown functions, validate inputs and units, treat retrieved content as untrusted, and require approval for consequential actions.

## LLM ↔ sheet mapper
The proposed mapper translates natural language into a typed plan: workbook, sheet, cell/range, function, dependencies, required inputs, and validation rules. It should emit a plan before writes or execution. Ambiguous mappings require clarification.

## Current implementation boundary
This repository implements page rendering, local Markdown search, and catalogue display. It does not route tasks to XLSL engines or execute workbook functions.
""",
'system/xlsl':"""# XLSL format specification

AURA XLSL is the proposed intelligent spreadsheet container described in the project brief. The intended model combines tabular workbook data with typed metadata, computational function references, and reproducibility records.

## Compatibility
The brief describes an Excel-compatible workbook using an XLSX-compatible backend while retaining the XLSL identity. The extension alone does not create a new Microsoft Excel file format. Until a formal container specification and reader/writer implementation exist, treat XLSL as an AURA-branded convention over a documented workbook representation.

Recommended practice: store a valid OOXML workbook internally; preserve imported bytes and checksums; record format and schema versions separately; validate sheet names, column types, formulas, external links, and macros. Never rename arbitrary binary content to XLSX and assume compatibility.

## Proposed metadata
| Field | Meaning |
|---|---|
| format_id | Stable identifier such as aura.xlsl |
| format_version | Container specification version |
| schema_version | Sheet and column contract version |
| workbook_id | Stable workbook identifier |
| created_at | UTC creation timestamp |
| author | Attribution |
| sheets | Ordered sheet registry |
| dependencies | Referenced engines, functions, and datasets |
| provenance | Source and transformation history |

## File family
The brief also describes XQSL, XSIM, XRLS, XAI, and XDIM as AURA conventions, not established Microsoft Office formats.

## Validation
A future validator should check archive integrity, required metadata, sheet uniqueness, cell typing, reference resolution, formula compatibility, dependency versions, and security boundaries.
""",
'system/pipelines':"""# AURA pipelines

## Intended flow
User request or source data → interpretation and validation → typed workbook and task plan → namespace selection → engine operation → validation and provenance → results and visualizations → audit log and Paperweb reference.

Every pipeline should declare inputs, outputs, dependencies, versions, resource requirements, side effects, failure behavior, and validation checks. Use explicit contracts rather than implicit sheet-name conventions.

Retries suit transient network or service failures, not invalid input or deterministic computation errors. Fallbacks must preserve semantic meaning and record alternate-engine use.

A research workflow may load cohort data through XLDATA, calculate statistics with XLMATH, record predictions through XLAI, and publish plots through XLVIZ. A quantum workflow may use XQSL and XSIM, but physical interpretation requires a validated model and explicit assumptions.

This page documents an architecture proposal. No cross-engine runtime is bundled here.
""",
'system/data-governance':"""# Data governance and safety

Classify records as public, internal, confidential, or restricted. Genomic, clinical, lifespan, and person-linked records require privacy review and appropriate legal and ethical safeguards.

## Minimum controls
- Collect only data needed for a defined purpose.
- Record consent, lawful basis, retention, and deletion rules where applicable.
- Remove direct identifiers from analytical datasets when possible.
- Restrict access by role and log sensitive access.
- Encrypt data in transit and at rest.
- Keep credentials and API keys in a secret manager, never in workbook cells or Git.
- Track source, transformations, model version, and data-quality checks.

Separate observed data, simulated values, synthetic examples, assumptions, and model outputs. Preserve units, uncertainty, missingness, cohort definitions, and exclusion criteria.

External documents and retrieved web content are untrusted inputs. Tool execution should be allowlisted, least-privilege, auditable, and approval-gated for consequential operations.
""",
'functions/core-functions':"""# Core function catalogue

A function is not considered executable merely because its name or signature appears in documentation.

## SUM_RANGE
- **Namespace:** XLMATH
- **Signature example:** SUM_RANGE(range)
- **Intended behavior:** add numeric values in a continuous cell range.
- **Example:** SUM_RANGE(A1:A20)
- **Status:** specification example; no runtime implementation was verified in this repository.

A production entry should include a stable identifier, namespace, signature, input/output types, unit behavior, null/error semantics, deterministic guarantees, version, dependencies, examples, and automated tests.
""",
'developers/extension-authoring':"""# Author an AURA extension

1. Define a unique namespace, purpose, supported file types, and non-goals.
2. Document inputs, outputs, types, units, optional fields, errors, compatibility, side effects, and permissions.
3. Implement a versioned handler. Separate parsing, validation, computation, and presentation. Never evaluate arbitrary workbook text as code.
4. Test normal, empty, malformed, boundary, unsupported-version, and failure cases.
5. Register the extension, create its reference page, link dependencies, and set maturity accurately.
6. Release with semantic versions, changelog entries, migration notes, checksums, and reviewable pull requests.
""",
'developers/contributing':"""# Contributing to AURA.PAPERWEB

Open an issue or describe the documentation gap. Create a focused branch. Keep changes scoped. Add tests when catalogue or routing behavior changes. Run local checks. Open a pull request with scope, evidence, limitations, and screenshots where useful.

## Documentation rules
- Prefer precise, verifiable statements.
- Label proposals and examples as such.
- Link upstream sources and record retrieval dates for changing facts.
- Do not invent workbook sheets, function signatures, model capabilities, or benchmarks.
- Preserve attribution and applicable licence notices.

## Local checks
    python -m compileall -q .
    python -m unittest discover -s tests -v
""",
'datasets/aura-the-auracle':"""# Dataset: Aura the Auracle

## Upstream source
[Edge-Agent-Reasoning-WebSearch-260K on Hugging Face](https://huggingface.co/datasets/yatin-superintelligence/Edge-Agent-Reasoning-WebSearch-260K)

This page documents supplied metadata; it does not mirror or independently validate the Parquet payload.

## Reported schema
| Column | Type | Supplied description |
|---|---|---|
| batch_index_id | int64 | Identifier linking a sample to a source prompt batch. |
| role | string | Simulated professional role. |
| industry | string | Industry or domain. |
| os | string | Operating-system context. |
| user_prompt | string | Initial user instruction. |
| agent_reasoning | string | Agent planning/reasoning text. |

## Reported details
- Configuration: xlsl
- File pattern: edge_reasoning_train_*.parquet
- Metadata examples: 263,098
- Metadata train bytes: 712,900,000
- Narrative examples: 260,293
- Narrative token total: approximately 692.1 million
- Narrative compute spend: approximately 1.47 billion tokens

## Discrepancies requiring validation
The supplied metadata and narrative disagree on example count (263,098 versus 260,293). Token totals are approximate and need a pinned tokenizer and precise column-inclusion rules. The stated byte count is a metadata value, not a guaranteed downloaded archive size.

## Validation workflow
Resolve the exact dataset revision and shard list; stream or download with pinned Datasets and PyArrow versions; confirm schema and row counts; check nulls, duplicate identifiers, duplicate prompts, and malformed records; recompute token counts with the declared tokenizer; sample quality, domain balance, sensitive content, and synthetic-data artifacts; publish revision, timestamp, code version, and checksums.

The brief positions the corpus as training material for task decomposition, uncertainty identification, verification planning, and search-query generation. Evaluate quality and suitability before fine-tuning or production use.

Treat the agent_reasoning column as dataset content, not as privileged or authoritative internal reasoning. Prefer concise rationales, evidence references, and structured verification traces.
"""
}
for name,extension_slug,purpose in EXTENSIONS:
    DOCS['extensions/'+extension_slug]=f"# {name}\n\n## Purpose\n{purpose}\n\n## Contracts and safety\nDeclare typed inputs and outputs, units, version compatibility, failure behavior, dependencies, and permissions. Validate data before execution. Keep credentials outside workbooks. Treat external material as untrusted.\n\n## Status\nDocumented design; no corresponding runtime handler is bundled in this Paperweb application.\n"
for name,group,purpose in SHEETS:
    DOCS['sheets/'+make_slug(name)]=f"# {name}\n\n**Group:** {group}  \n**Status:** Documented design — workbook implementation not verified.\n\n## Purpose\n{purpose}\n\n## Suggested data contract\nUse stable identifiers, explicit types and units, source provenance, timestamps, and versioned schema definitions. Reject invalid records rather than silently coercing them. Healthcare, lifespan, and genomic records require privacy, consent, access-control, and retention safeguards.\n\n## Connections\nThis sheet may connect to XLDATA, XLAI, XLMATH, XSIM, or XLVIZ workflows where relevant. Declare dependencies explicitly rather than inferring them from sheet names.\n\n## Examples\nAdd real workbook examples only after inspecting the source XLSL workbook. No live cell addresses or formulas are asserted here.\n"


# Additional portal pages derived from the supplied Aura File Ecosystem specification.
DOCS.update({
'formats/xqsl': """# XQSL — Quantum Spreadsheet Language

**Purpose:** A structured representation for quantum states, qubits, entanglement, teleportation experiments, and noise models.

## Suggested workbook areas
- Qubits: register identifiers, basis labels, amplitudes, and normalization checks.
- Entanglement: subsystem references, state descriptions, and measurement context.
- Teleportation: protocol steps, classical communication records, and outcome validation.
- Noise_Models: channel assumptions, parameters, and simulator provenance.

## Mathematical invariant
For a normalized pure single-qubit state, |α|² + |β|² = 1. State conventions, basis ordering, units, and numerical tolerances must be explicit.

## Interoperability
Qiskit, Cirq, and Rigetti tooling are integration targets, not services provided by this documentation app.
""",
'formats/xsim': """# XSIM — Simulation Spreadsheet

**Purpose:** A structured record for computational experiments across mathematics, physics, and interdisciplinary research.

## Suggested fields
| Field | Meaning |
|---|---|
| Simulation_ID | Stable experiment identifier |
| Input_Data | Versioned input references |
| Governing_Equations | Equations and assumptions |
| Solver_Method | Named solver and version |
| Output_Parameters | Result references |
| Error_Margin | Tolerance and uncertainty |
| Notes | Interpretation and limitations |

Record solver versions, units, random seeds, initial conditions, and reproducibility metadata. Speculative scenarios must be labelled as hypothetical.
""",
'formats/xrls': """# XRLS — Reasoning Layer Spreadsheet

**Purpose:** A structured representation of premises, operators, conclusions, evidence, and validation status.

## Suggested fields
| Field | Meaning |
|---|---|
| Premise | First proposition |
| Logical_Operator | Formal connective or inference rule |
| Secondary_Premise | Supporting proposition |
| Conclusion | Derived statement |
| Truth_Value | Evaluated logical status |
| Confidence | Calibrated estimate with method |
| Notes | Evidence and assumptions |

Confidence is not a substitute for proof. Preserve provenance and make contradiction checks explicit.
""",
'formats/xai': """# XAI — AI-Enhanced Spreadsheet

**Purpose:** A workbook extension for recording model context, prompts, outputs, tool references, and reproducibility metadata alongside tabular data.

## Suggested layers
- Data layer: source records and schema.
- AI run layer: run ID, model/version, prompt template ID, input references, output references, and timestamps.
- Evaluation layer: metrics, human review, uncertainty, and safety notes.

Do not store secrets, access tokens, or unnecessary personal data in a workbook. Treat model outputs as untrusted until reviewed.
""",
'formats/xdim': """# XDIM — Dimensional Models File

**Purpose:** A structured container for higher-dimensional geometry and mathematical model references.

## Suggested fields
| Field | Meaning |
|---|---|
| Model_ID | Stable model identifier |
| Dimension_Count | Dimension count |
| Geometry_Type | Declared geometry |
| Transformation_Matrix | Matrix or tensor reference |
| Tensor_Fields | Typed field references |
| Physical_Interpretation | Interpretation and assumptions |
| Notes | Limitations and provenance |

Every model must declare its baseline and coordinate conventions. Mathematical representations do not by themselves establish physical realizability.
""",
'research/quantum-paper': """# Aura Quantum Paper — Research Note

**Record type:** Conceptual research note / draft.  
**Author:** Seriki Yakub.  
**Project context:** Aura File Ecosystem.

## Scope
This research note describes an intended interactive quantum-circuit environment with gate construction, multi-qubit state representations, amplitude visualization, circuit JSON interchange, and future accelerated simulation.

## Proposed gate set
Hadamard (H), Pauli-X, Pauli-Y, Pauli-Z, controlled-NOT (CNOT), and Toffoli.

## Validation requirements
A research-grade implementation must define basis ordering, gate matrices, state normalization, numerical precision, measurement semantics, noise models, and reproducible test vectors. GPU acceleration, fractional-amplitude extensions, and quantum teleportation experiments require independent implementation and validation.

## Capability boundary
The AURA.PAPERWEB browser workbench is an educational client-side prototype. It is not a verified GPU simulator, quantum hardware interface, or scientific result generator.
""",
'research/bibliography': """# Bibliography and citation records

## Aura.Xlsl

~~~bibtex
@misc{yakub_aura_2025,
  author    = {Yakub, Seriki},
  title     = {Aura.Xlsl (Revision 668d721)},
  year      = {2025},
  url       = {https://huggingface.co/datasets/Seriki/Aura.Xlsl},
  doi       = {10.57967/hf/6674},
  publisher = {Aura / Hugging Face}
}
~~~

Bibliographic metadata is transcribed from the project brief and should be checked against the publisher record before formal publication.
""",
'research/model-task-taxonomy': """# Model task taxonomy

The project brief names a broad set of model task categories. These are catalogue tags and do not establish that a model or inference endpoint is available.

## Language and reasoning
Text generation, sentence similarity, fill-mask, text classification, token classification, translation, summarization, question answering, table question answering, and feature extraction.

## Audio
Audio classification, automatic speech recognition, text-to-speech, and audio-to-audio transformation.

## Vision and multimodal
Image-to-text, image generation, image-to-3D, object detection, video classification, and depth estimation.

## Scientific and specialist domains
Science, chemistry, biology, medical research, mathematics, and quantum-computing research. Medical and genomic workflows require strict governance, provenance, and expert validation.
"""
})
CATALOG["formats"] = [
    {"name": ".xlsl", "slug": "xlsl", "purpose": "Core intelligent STEM workbook; Aura-defined format concept.", "status": "documented-design"},
    {"name": ".xqsl", "slug": "xqsl", "purpose": "Quantum spreadsheet concepts.", "status": "documented-design"},
    {"name": ".xsim", "slug": "xsim", "purpose": "Simulation records.", "status": "documented-design"},
    {"name": ".xrls", "slug": "xrls", "purpose": "Structured reasoning records.", "status": "documented-design"},
    {"name": ".xai", "slug": "xai", "purpose": "AI context and reproducibility layer.", "status": "documented-design"},
    {"name": ".xdim", "slug": "xdim", "purpose": "Dimensional model records.", "status": "documented-design"}
]
CATALOG["papers"] = [
    {"title": "Aura File Ecosystem — v0.1", "author": "Seriki Yakub", "year": 2025, "status": "project-specification"},
    {"title": "Aura Quantum Paper", "author": "Seriki Yakub", "year": 2025, "status": "conceptual-research-note"}
]
