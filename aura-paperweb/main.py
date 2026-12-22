"""FastHTML application for AURA.PAPERWEB — research portal."""
import json
import markdown
from fasthtml.common import *
from content import CATALOG, DOCS
from service_integration import register_service_routes

CSS = """
:root{color-scheme:dark;--bg:#070b13;--panel:#101827;--panel2:#142238;--line:#27364c;--ink:#eef4ff;--muted:#9eacc1;--cyan:#72ead8;--violet:#b7a4ff;--gold:#e8c98a}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(ellipse at 78% -12%,#243b69 0,transparent 38%),radial-gradient(ellipse at 5% 38%,#122b32 0,transparent 30%),var(--bg);color:var(--ink);font:15px/1.7 Inter,ui-sans-serif,system-ui,sans-serif}a{color:var(--cyan);text-decoration:none}a:hover{text-decoration:underline}.wrap{width:min(1180px,calc(100% - 40px));margin:auto}.topbar{border-bottom:1px solid var(--line);background:#080d17e8;position:sticky;top:0;backdrop-filter:blur(18px);z-index:20}.nav{display:flex;align-items:center;justify-content:space-between;gap:22px;padding:14px 0}.brand{font-weight:900;letter-spacing:.1em;color:var(--ink);white-space:nowrap}.brand-mark{color:var(--cyan)}.navlinks{display:flex;gap:17px;flex-wrap:wrap;font-size:.9rem;color:var(--muted)}.navlinks a{color:#c8d5e8}.navlinks a:hover{color:var(--cyan)}main{padding:36px 0 86px}.hero{padding:70px 0 56px;max-width:920px}.eyebrow{color:var(--cyan);text-transform:uppercase;letter-spacing:.2em;font-size:.73rem;font-weight:800}.hero h1{font-size:clamp(3rem,8vw,6.7rem);line-height:.98;letter-spacing:-.065em;margin:18px 0 24px}.hero h1 em{font-style:normal;color:var(--cyan)}h1{font-size:clamp(2.2rem,5vw,4rem);line-height:1.08;letter-spacing:-.05em;margin:12px 0 18px}h2{font-size:clamp(1.5rem,3vw,2.2rem);letter-spacing:-.035em;margin:46px 0 12px}h3{margin:7px 0;font-size:1.15rem;line-height:1.3}.lead{font-size:1.18rem;color:#c6d3e6;max-width:760px}.muted{color:var(--muted)}.search{display:flex;gap:10px;max-width:760px;margin:30px 0}.search input,.field{flex:1;min-width:0;background:#0d1522;border:1px solid var(--line);border-radius:12px;padding:14px 16px;color:var(--ink);font:inherit}.btn{display:inline-flex;align-items:center;justify-content:center;border:1px solid #83e8dc;border-radius:12px;padding:12px 18px;background:linear-gradient(120deg,#72ead8,#b7a4ff);color:#071018;font-weight:850;cursor:pointer}.btn.secondary{background:#111d2d;color:var(--ink);border-color:var(--line)}.btn:hover{filter:brightness(1.08);text-decoration:none}.actions{display:flex;gap:12px;flex-wrap:wrap;margin:26px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:15px;margin:22px 0}.card{display:block;background:linear-gradient(145deg,#152239,#0d1522);border:1px solid var(--line);border-radius:18px;padding:22px;color:var(--ink);min-height:164px;transition:transform .18s,border-color .18s}.card:hover{border-color:var(--cyan);transform:translateY(-2px);text-decoration:none}.kicker{color:var(--cyan);font-size:.73rem;text-transform:uppercase;letter-spacing:.13em;font-weight:800}.card p{color:var(--muted);margin:8px 0 13px}.tag{display:inline-block;border:1px solid #33445d;border-radius:999px;padding:3px 9px;color:#c4d1e4;font-size:.75rem}.statrow{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:28px 0}.stat{background:#101a2a;border:1px solid var(--line);border-radius:15px;padding:17px}.stat strong{display:block;font-size:1.8rem;color:var(--cyan);letter-spacing:-.04em}.stat span{font-size:.82rem;color:var(--muted)}.band{border:1px solid var(--line);border-radius:22px;padding:26px;background:linear-gradient(130deg,#13243a,#101625 75%);margin:28px 0}.band p{color:#c4d0e2}.notice{background:#172338;border:1px solid #3a4d69;border-radius:14px;padding:16px;margin:20px 0;color:#d3deed}.layout{display:grid;grid-template-columns:235px minmax(0,1fr);gap:42px}.sidebar{border-right:1px solid var(--line);padding-right:20px}.sidebar h3{font-size:.76rem;color:var(--muted);text-transform:uppercase;letter-spacing:.12em}.sidebar a{display:block;padding:5px 0;color:#c3d0e5;font-size:.9rem}article{min-width:0;max-width:850px}article h1{font-size:clamp(2rem,5vw,3.4rem)}article p,article li{color:#c5d1e3}article code,code{background:#1a2740;border-radius:5px;padding:2px 5px}article pre{overflow:auto;background:#050812;border:1px solid var(--line);padding:16px;border-radius:12px}table{width:100%;border-collapse:collapse;display:block;overflow:auto}th,td{text-align:left;border-bottom:1px solid var(--line);padding:10px}th{color:var(--cyan)}.split{display:grid;grid-template-columns:1.1fr .9fr;gap:18px}.panel{background:#0e1725;border:1px solid var(--line);border-radius:18px;padding:20px}.panel h3{margin-top:0}.pill{display:inline-block;border-radius:999px;background:#152a37;color:var(--cyan);padding:5px 10px;font-size:.75rem}.circuit-board{display:grid;gap:10px;margin:18px 0}.wire{min-height:55px;border:1px dashed #41536b;border-radius:12px;padding:9px;display:flex;align-items:center;gap:8px;background:#0a1220}.wire-label{width:38px;color:var(--gold);font-weight:800}.gate{border:1px solid #58728d;background:#172b42;color:#e8f2ff;border-radius:9px;padding:7px 11px;font-weight:800;cursor:grab}.gate-chip{border:1px solid #5b7992;background:#1c344b;border-radius:9px;padding:7px 11px;color:#dff9f5}.gate-palette{display:flex;gap:8px;flex-wrap:wrap}.state-list{font:13px/1.7 ui-monospace,monospace;color:#c9d8ea;white-space:pre-wrap;overflow-wrap:anywhere}.footer{border-top:1px solid var(--line);padding:27px 0 48px;color:var(--muted);font-size:.86rem}.footer-grid{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}.mobile-note{display:none}@media(max-width:820px){.nav{align-items:flex-start;flex-direction:column}.navlinks{gap:12px}.hero{padding-top:42px}.layout{grid-template-columns:1fr}.sidebar{border:0;border-bottom:1px solid var(--line);padding-bottom:15px}.split{grid-template-columns:1fr}.statrow{grid-template-columns:repeat(2,1fr)}}@media(max-width:520px){.wrap{width:min(100% - 28px,1180px)}.search{flex-direction:column}.statrow{grid-template-columns:repeat(2,1fr)}.mobile-note{display:block}}
"""

app, rt = fast_app(hdrs=(Style(CSS),))

def page(title, *content):
    nav = Div(A(Span("AURA", cls="brand-mark"), ".PAPERWEB", href="/", cls="brand"),
              Div(A("Explore", href="/explore"), A("Papers", href="/papers"),
                  A("Workbooks", href="/workbooks"), A("Formats", href="/formats"),
                  A("Quantum", href="/quantum"), A("Research", href="/research"),
                  A("Science", href="/science"), A("Notebooks", href="/notebooks"),
                  A("Datasets", href="/datasets"), A("Gallery", href="/gallery"),
                  A("Service", href="/service"), A("Docs", href="/docs/index"), cls="navlinks"), cls="nav wrap")
    footer = Div(Div(P("AURA.PAPERWEB · The intelligence web"), P("AURA File Ecosystem v0.1 · Seriki Yakub · 2025"), cls="footer-grid"), cls="wrap")
    return Titled(title + " · AURA.PAPERWEB", Header(nav, cls="topbar"), Main(Div(*content, cls="wrap")), Footer(footer, cls="footer"))

def cards(items):
    return Div(*[A(Div(Span(x.get("kicker", "AURA LIBRARY"), cls="kicker"), H3(x["title"]),
                       P(x["description"]), Span(x.get("status", "Documentation"), cls="tag")),
                  href=x["href"], cls="card") for x in items], cls="grid")

def sidebar():
    groups = [("Start", [("Overview", "/docs/index"), ("System architecture", "/docs/system/engines"),
                         ("XLSL format", "/docs/system/xlsl"), ("Pipelines", "/docs/system/pipelines")]),
              ("Library", [("Extensions", "/extensions"), ("Workbook sheets", "/sheets"),
                           ("Functions", "/docs/functions/core-functions"), ("Dataset", "/docs/datasets/aura-the-auracle")]),
              ("Research", [("Papers", "/papers"), ("Quantum laboratory", "/quantum"), ("Playground", "/playground")]),
              ("Develop", [("Extension authoring", "/docs/developers/extension-authoring"),
                           ("Contributing", "/docs/developers/contributing")])]
    return Aside(*[Div(H3(group), *[A(label, href=url) for label, url in links]) for group, links in groups], cls="sidebar")

def render_doc(key):
    return NotStr(markdown.markdown(DOCS[key], extensions=["fenced_code", "tables", "toc"]))

@rt("/")
def home():
    return page("Scientific papers and intelligent workbooks",
        Section(Span("AURA FILE ECOSYSTEM · RESEARCH PORTAL", cls="eyebrow"),
                H1("Knowledge, connected."),
                P("A scientific paper and workbook universe for mathematics, AI, quantum computing, simulation, and reproducible research.", cls="lead"),
                Form(Input(name="q", type="search", placeholder="Search papers, formats, sheets, datasets and research…", aria_label="Search AURA.PAPERWEB"),
                     Button("Search", cls="btn"), action="/search", method="get", cls="search"),
                Div(A("Explore the library", href="/explore", cls="btn"), A("Open quantum lab", href="/playground", cls="btn secondary"), cls="actions"),
                cls="hero"),
        Div(Div(Strong("06"), Span("file-format concepts"), cls="stat"),
            Div(Strong("33"), Span("workbook sheet concepts"), cls="stat"),
            Div(Strong("12"), Span("extension namespaces"), cls="stat"),
            Div(Strong("01"), Span("connected research portal"), cls="stat"), cls="statrow"),
        H2("Explore the research universe"),
        cards([{"title":"Scientific papers","description":"Research notes, technical papers, citations, and reproducibility records.","href":"/papers","kicker":"PAPER LIBRARY"},
               {"title":"Workbook explorer","description":"Navigate Aura XLSL concepts, sheets, metadata, and data contracts.","href":"/workbooks","kicker":"INTELLIGENT WORKBOOKS"},
               {"title":"File format registry","description":"Understand XLSL, XQSL, XSIM, XRLS, XAI, and XDIM.","href":"/formats","kicker":"AURA FORMATS"},
               {"title":"Quantum laboratory","description":"Explore circuit concepts and the browser-based circuit workbench.","href":"/quantum","kicker":"QUANTUM COMPUTING"},
               {"title":"AI & model research","description":"Model task categories, dataset provenance, evaluation, and responsible use.","href":"/research","kicker":"AI RESEARCH"},
               {"title":"Developer documentation","description":"Architecture, extension contracts, APIs, and contribution guides.","href":"/docs/index","kicker":"DOCUMENTATION"},
               {"title":"Scientific domains","description":"Dedicated pages for mathematics, physics, medicine, biology, chemistry, and quantum research.","href":"/science","kicker":"DISCIPLINES"},
               {"title":"Research notebooks","description":"Notebook workflows, reproducibility, and computational experiments.","href":"/notebooks","kicker":"NOTEBOOKS"},
               {"title":"Dataset library","description":"Dataset sources, schema, licensing, and ingestion validation.","href":"/datasets","kicker":"DATA"},
               {"title":"Visual research library","description":"Project images and scientific visual references.","href":"/gallery","kicker":"VISUALS"},
               {"title":"Developer API","description":"Catalogue and health endpoints with future integration boundaries.","href":"/api","kicker":"API"}]),
        Div(H2("Research should be inspectable"), P("Every page distinguishes implemented software from documented designs, experimental prototypes, and proposed capabilities. A description of a GPU backend, model, or simulator is not proof that the service is deployed."), cls="band"))

@rt("/explore")
def explore():
    return page("Explore AURA", H1("Explore the intelligence web"),
        P("Browse the interconnected catalogue of formats, workbook concepts, scientific research, and developer resources.", cls="lead"),
        cards([{"title":"Paper library","description":"Scientific papers and technical research records.","href":"/papers"},
               {"title":"Workbook explorer","description":"Sheets, schemas, and workbook architecture.","href":"/workbooks"},
               {"title":"File formats","description":"Core Aura file-format concepts.","href":"/formats"},
               {"title":"Quantum laboratory","description":"Quantum circuits, states, and simulator scope.","href":"/quantum"},
               {"title":"Dataset research","description":"Dataset schema, provenance, and validation notes.","href":"/research"},
               {"title":"Documentation","description":"System architecture and developer references.","href":"/docs/index"}]))

@rt("/papers")
def papers():
    return page("Scientific papers", H1("Scientific paper library"),
        P("A structured home for AURA research papers, specifications, experiment reports, and bibliographic records.", cls="lead"),
        Div(Span("PAPER RECORD · DRAFT", cls="pill"), H2("Aura File Ecosystem — v0.1"),
            P("Author: Seriki Yakub · Date supplied: 2025 · Project: Aura File Ecosystem"),
            P("A research and engineering specification for interoperable workbooks, computational extensions, and reproducible STEM workflows."),
            P(A("View BibTeX record", href="/docs/research/bibliography"), " · ", A("Explore file formats", href="/formats")), cls="band"),
        cards([{"title":"Aura Quantum Paper","description":"Conceptual paper record for qubits, entanglement, teleportation, and circuit workflows. Research claims require independent scientific validation.","href":"/docs/research/quantum-paper","kicker":"RESEARCH NOTE","status":"Draft concept"},
               {"title":"XLSL format specification","description":"Workbook structure, metadata, compatibility, and extension model.","href":"/docs/system/xlsl","kicker":"TECHNICAL SPECIFICATION","status":"Documented design"},
               {"title":"Dataset methodology","description":"Provenance and validation plan for the Edge-Agent-Reasoning-WebSearch corpus.","href":"/docs/datasets/aura-the-auracle","kicker":"DATASET NOTE","status":"Validation pending"}]))

@rt("/workbooks")
def workbooks():
    return page("Workbook explorer", H1("Aura workbook ecosystem"),
        P("The workbook is intended to be the shared data hub for mathematics, physics, AI, quantum experiments, simulations, and governed research.", cls="lead"),
        Div(Span("SOURCE STATUS · NOT VERIFIED IN THIS REPOSITORY", cls="pill"), H2("Aura_Full_Project.xlsl"),
            P("The requested Web4application source repository is not available through the connected account. A related ", A("read-only fork", href="https://github.com/Qubuhub-org/Paperweb.aura.build"), " is visible, but its tree contains multiple .xlsl/.xlsx candidates, including empty and duplicate-content files. The canonical workbook cannot be selected safely yet; this catalogue remains specification-derived."),
            P(A("Open the referenced GitHub repository", href="https://github.com/Web4application/Aura_Full_Project.xlsl"), " · ", A("Browse workbook sheets", href="/sheets")), cls="notice"),
        cards([{"title":"Core workbook","description":"Overview, Data, AI Input, Quantum Input, Results, and shared metadata.","href":"/docs/sheets/overview","kicker":"WORKBOOK LAYER"},
               {"title":"Mathematics & physics","description":"Pure mathematics, further mathematics, applied physics, advanced mathematics, and experiments.","href":"/docs/sheets/advanced-mathematics","kicker":"STEM"},
               {"title":"AI & reasoning","description":"AI inputs, model configuration, reasoning logic, and model result logs.","href":"/docs/sheets/ai-modeling","kicker":"INTELLIGENCE"},
               {"title":"Healthcare & genomics","description":"Lifespan, clinical, genomic, and cohort analytics concepts with privacy safeguards.","href":"/docs/sheets/healthcare-analytics","kicker":"RESEARCH"},
               {"title":"Governance & operations","description":"Ethics, economics, collaboration, visualization, and deployment records.","href":"/docs/sheets/ethics-notes","kicker":"GOVERNANCE"}]))

@rt("/formats")
def formats():
    items = [
        {"title":".xlsl","description":"Logic spreadsheet: the general-purpose STEM and reasoning workbook hub.","href":"/docs/system/xlsl","kicker":"CORE FORMAT"},
        {"title":".xqsl","description":"Quantum states, qubits, entanglement, and teleportation experiment records.","href":"/docs/formats/xqsl","kicker":"QUANTUM"},
        {"title":".xsim","description":"Simulation inputs, equations, solvers, outputs, and error margins.","href":"/docs/formats/xsim","kicker":"SIMULATION"},
        {"title":".xrls","description":"Structured premises, operators, conclusions, and confidence records.","href":"/docs/formats/xrls","kicker":"REASONING"},
        {"title":".xai","description":"AI context and reproducibility metadata associated with workbook data.","href":"/docs/formats/xai","kicker":"AI LAYER"},
        {"title":".xdim","description":"Higher-dimensional geometry, matrices, tensors, and model references.","href":"/docs/formats/xdim","kicker":"DIMENSIONAL MODELS"}
    ]
    return page("Aura file formats", H1("The Aura file format family"),
        P("A family of documented file concepts designed to share structured data and reproducible computational context.", cls="lead"),
        Div(P("Compatibility note: .xlsl is an Aura-defined extension, not a native Microsoft Excel extension. A compatible implementation may store an XLSX payload internally or export to .xlsx; file identity and payload format must be declared explicitly."), cls="notice"),
        cards(items))

@rt("/quantum")
def quantum():
    return page("Quantum laboratory", H1("Quantum laboratory"),
        P("Explore the proposed Aura quantum data model and a small browser-based state-vector workbench.", cls="lead"),
        cards([{"title":"Quantum spreadsheet · .xqsl","description":"Represent qubit states, entanglement, teleportation, and noise models.","href":"/docs/formats/xqsl","kicker":"FORMAT"},
               {"title":"Circuit workbench","description":"Arrange gates, simulate a small state vector, and export circuit JSON.","href":"/playground","kicker":"INTERACTIVE PROTOTYPE","status":"Client-side demo"},
               {"title":"Quantum research paper","description":"Read the conceptual research record and its validation boundaries.","href":"/docs/research/quantum-paper","kicker":"PAPER"},
               {"title":"Interoperability","description":"Documented integration targets include Qiskit, Cirq, and Rigetti tools.","href":"/docs/system/pipelines","kicker":"PIPELINES"}]),
        Div(H2("State normalization"), P("For a single qubit, a normalized pure state satisfies |α|² + |β|² = 1. This workbench uses a small client-side state-vector implementation; it is not a GPU backend or a substitute for validated quantum SDKs."), cls="band"))

@rt("/playground")
def playground():
    js = """
(function(){
const n=3, size=1<<n; let circuit=[]; let state=Array.from({length:size},(_,i)=>[i===0?1:0,0]);
const names=['H','X','Y','Z','CNOT','TOFFOLI'];
const el=id=>document.getElementById(id);
function addGate(g,q){q=Number(q);if(g==='CNOT')q=Math.min(q,1);if(g==='TOFFOLI')q=0;circuit.push({gate:g,q:q});draw();}
function draw(){el('circuit').innerHTML='';for(let q=0;q<n;q++){const lane=document.createElement('div');lane.className='wire';lane.dataset.q=q;lane.innerHTML='<span class="wire-label">q'+q+'</span>';circuit.forEach((x,i)=>{if(x.q===q || ((x.gate==='CNOT'||x.gate==='TOFFOLI')&&q> x.q && q<=(x.gate==='CNOT'?x.q+1:x.q+2))){const chip=document.createElement('span');chip.className='gate-chip';chip.textContent=x.gate+(x.q===q?'':' · linked');chip.title='Click to remove';chip.onclick=()=>{circuit.splice(i,1);draw();};lane.appendChild(chip);}});lane.ondragover=e=>e.preventDefault();lane.ondrop=e=>{e.preventDefault();const g=e.dataTransfer.getData('text/plain');if(g)addGate(g,q);};el('circuit').appendChild(lane);}el('circuit-count').textContent=circuit.length+' gate(s)';}
function cMul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];}
function single(q,m){const bit=1<<q;for(let i=0;i<size;i++){if(i&bit)continue;const j=i|bit,a=state[i],b=state[j];state[i]=[0,0];state[j]=[0,0];const aa=cMul(m[0][0],a),ab=cMul(m[0][1],b),ba=cMul(m[1][0],a),bb=cMul(m[1][1],b);state[i]=[aa[0]+ab[0],aa[1]+ab[1]];state[j]=[ba[0]+bb[0],ba[1]+bb[1]];}}
function swap(i,j){const t=state[i];state[i]=state[j];state[j]=t;}
function run(){state=Array.from({length:size},(_,i)=>[i===0?1:0,0]);for(const x of circuit){const q=x.q;if(x.gate==='H'){const s=1/Math.sqrt(2);single(q,[[[s,0],[s,0]],[[s,0],[-s,0]]]);}else if(x.gate==='X')single(q,[[[0,0],[1,0]],[[1,0],[0,0]]]);else if(x.gate==='Y')single(q,[[[0,0],[0,-1]],[[0,1],[0,0]]]);else if(x.gate==='Z')single(q,[[[1,0],[0,0]],[[0,0],[-1,0]]]);else if(x.gate==='CNOT'){const c=1<<q,t=1<<Math.min(q+1,2);for(let i=0;i<size;i++)if((i&c)&&!(i&t))swap(i,i|t);}else if(x.gate==='TOFFOLI'){const c1=1<<q,c2=1<<Math.min(q+1,2),t=1<<Math.min(q+2,2);if(t!==c1&&t!==c2)for(let i=0;i<size;i++)if((i&c1)&&(i&c2)&&!(i&t))swap(i,i|t);}}
const rows=state.map((a,i)=>{const prob=a[0]*a[0]+a[1]*a[1];return '|'+i.toString(2).padStart(n,'0')+'⟩  '+a[0].toFixed(5)+(a[1]<0?' − ':' + ')+Math.abs(a[1]).toFixed(5)+'i   P='+prob.toFixed(5);});el('state-output').textContent=rows.join('\\n');}
document.querySelectorAll('[data-gate]').forEach(b=>{b.draggable=true;b.addEventListener('dragstart',e=>e.dataTransfer.setData('text/plain',b.dataset.gate));b.addEventListener('click',()=>addGate(b.dataset.gate,Number(el('qubit').value)));});
el('run-circuit').onclick=run;el('clear-circuit').onclick=()=>{circuit=[];state=Array.from({length:size},(_,i)=>[i===0?1:0]);draw();el('state-output').textContent='Circuit cleared. Run to calculate amplitudes.';};
el('export-circuit').onclick=()=>{const blob=new Blob([JSON.stringify({format:'aura-circuit-v1',qubits:n,gates:circuit},null,2)],{type:'application/json'});const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='aura-quantum-circuit.json';a.click();URL.revokeObjectURL(a.href);};
el('import-circuit').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const data=JSON.parse(await f.text());if(data.format!=='aura-circuit-v1'||!Array.isArray(data.gates))throw Error('Unsupported circuit JSON');circuit=data.gates.filter(x=>names.includes(x.gate)&&Number.isInteger(x.q)&&x.q>=0&&x.q<n);draw();}catch(err){alert('Could not load circuit: '+err.message);}e.target.value='';};
draw();
})();
"""
    return page("Quantum circuit playground", H1("Quantum circuit workbench"),
        P("Drag a gate onto a qubit lane, or tap a gate to add it to the selected qubit. Run the circuit to inspect its state-vector amplitudes.", cls="lead"),
        Div(P("Prototype boundary: this is a browser-side, three-qubit educational state-vector demo. It does not use a GPU, remote quantum hardware, or Qiskit/Cirq. Multi-qubit gate placement is illustrative and should be validated before research use."), cls="notice"),
        Div(Div(H3("Gate palette"), P("Drag gates onto a lane or select a qubit and tap a gate."), Div(*[Button(g, data_gate=g, cls="gate") for g in ("H","X","Y","Z","CNOT","TOFFOLI")], cls="gate-palette"),
                P("Selected qubit"), Select(Option("q0",value="0"),Option("q1",value="1"),Option("q2",value="2"),id="qubit",cls="field"),
                Div(Button("Run circuit",id="run-circuit",cls="btn"),Button("Clear",id="clear-circuit",cls="btn secondary"),cls="actions"),
                Div(Span("0 gate(s)",id="circuit-count",cls="pill"),Div(id="circuit",cls="circuit-board")),
                Div(Button("Export JSON",id="export-circuit",cls="btn secondary"),Label("Import JSON",cls="muted"),Input(type="file",id="import-circuit",accept="application/json"),cls="actions"),cls="panel"),
             Div(H3("State-vector output"),P("Initial state: |000⟩"),Pre(id="state-output",cls="state-list"),P("Probabilities are computed from the displayed complex amplitudes.",cls="muted"),cls="panel"),cls="split"),
        Script(js))

@rt("/research")
def research():
    return page("Research and datasets", H1("Research, datasets & reproducibility"),
        P("A transparent research index for datasets, model tasks, scientific workflows, and experimental provenance.", cls="lead"),
        cards([{"title":"Edge-Agent-Reasoning-WebSearch-260K","description":"Hugging Face dataset record, schema notes, and validation checklist.","href":"/docs/datasets/aura-the-auracle","kicker":"DATASET","status":"External data not ingested"},
               {"title":"AI task taxonomy","description":"Text generation, similarity, classification, extraction, question answering, and multimodal tasks.","href":"/docs/research/model-task-taxonomy","kicker":"MODEL RESEARCH"},
               {"title":"Research ethics","description":"Privacy, consent, fairness, sensitive data, and scientific reproducibility.","href":"/docs/system/data-governance","kicker":"GOVERNANCE"},
               {"title":"Quantum research","description":"Quantum states, circuit experiments, and scientific claims requiring validation.","href":"/docs/research/quantum-paper","kicker":"QUANTUM"}]),
        Div(P("Dataset statistics in the source brief conflict: the metadata and narrative report different example counts. The portal preserves that discrepancy and does not publish a single reconciled figure until the pinned dataset revision is inspected."), cls="notice"))

@rt("/extensions")
def extensions():
    return page("Extension library", H1("Extension library"),
        P("Namespaces group related capabilities. Entries are documented designs until implementation evidence is linked.", cls="lead"),
        cards([{"title":x["name"],"description":x["purpose"],"href":"/docs/extensions/"+x["slug"],"kicker":x["namespace"],"status":x["status"]} for x in CATALOG["extensions"]]))

@rt("/sheets")
def sheets():
    return page("Workbook sheets", H1("Workbook sheet explorer"),
        P("The named sheet concepts collected from the supplied specification. Their presence in the source workbook has not yet been verified.", cls="lead"),
        cards([{"title":x["name"],"description":x["purpose"],"href":"/docs/sheets/"+x["slug"],"kicker":x["group"],"status":x["status"]} for x in CATALOG["sheets"]]))

@rt("/search")
def search(q: str = ""):
    query=q.strip().lower(); results=[]
    if query:
        for key,body in DOCS.items():
            if query in body.lower() or query in key.lower():
                title=next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")),key)
                excerpt=next((line.strip() for line in body.splitlines() if query in line.lower() and line.strip()),"Matching documentation page.")
                results.append({"title":title,"description":excerpt[:180],"href":"/docs/"+key,"kicker":key.split("/")[0]})
    return page("Search",H1("Search the AURA library"),
        Form(Input(name="q",type="search",value=q,placeholder="Search AURA.PAPERWEB…"),Button("Search",cls="btn"),action="/search",method="get",cls="search"),
        P((str(len(results))+" result(s) for “"+q+"”.") if query else "Enter a term to search."),
        cards(results) if results else P("No matching pages yet.",cls="muted"))

@rt("/docs/{section}/{slug}")
def docs_page(section: str, slug: str):
    key=section+"/"+slug
    if key not in DOCS:return page("Not found",H1("Page not found"),A("Return to the library",href="/explore"))
    title=key.split("/")[-1].replace("-"," ").title()
    return page(title,Div(sidebar(),Article(render_doc(key)),cls="layout"))

@rt("/docs/{slug}")
def docs_root(slug: str):
    if slug=="index":return page("Documentation",Div(sidebar(),Article(render_doc("index")),cls="layout"))
    return page("Not found",H1("Page not found"),A("Open documentation",href="/docs/index"))

@rt("/api/catalog")
def api_catalog():return JSONResponse(CATALOG)

@rt("/health")
def health():return JSONResponse({"status":"ok","service":"aura-paperweb","catalog_version":CATALOG["version"]})

from domain_pages import register_domain_routes
register_domain_routes(rt, page, cards)
register_service_routes(rt)

if __name__=="__main__":serve()
