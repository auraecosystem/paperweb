"""FastHTML application for AURA.PAPERWEB."""
import markdown
from fasthtml.common import *
from content import CATALOG, DOCS

CSS = """
:root{color-scheme:dark;--bg:#080b14;--panel:#111827;--line:#26334a;--ink:#edf3ff;--muted:#9aabc4;--cyan:#65e2d0;--violet:#a99aff}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 80% -10%,#1a2850 0,transparent 42%),var(--bg);color:var(--ink);font:16px/1.65 Inter,system-ui,sans-serif}a{color:var(--cyan);text-decoration:none}a:hover{text-decoration:underline}.wrap{width:min(1160px,calc(100% - 40px));margin:auto}.topbar{border-bottom:1px solid var(--line);background:#080b14dd;position:sticky;top:0;backdrop-filter:blur(16px);z-index:5}.nav{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:15px 0}.brand{font-weight:800;letter-spacing:.08em;color:var(--ink)}.navlinks{display:flex;gap:20px;flex-wrap:wrap;font-size:.92rem;color:var(--muted)}main{padding:42px 0 80px}.hero{padding:66px 0 44px;max-width:850px}.eyebrow{color:var(--cyan);text-transform:uppercase;letter-spacing:.18em;font-size:.76rem;font-weight:750}h1{font-size:clamp(2.7rem,7vw,5.5rem);line-height:1.02;letter-spacing:-.055em;margin:14px 0 22px}h2{letter-spacing:-.025em;margin-top:2em}.lead{font-size:1.2rem;color:#c2cee1;max-width:720px}.search{display:flex;gap:10px;max-width:720px;margin:28px 0}.search input{flex:1;min-width:0;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:15px;color:var(--ink);font:inherit}.btn{border:0;border-radius:12px;padding:13px 19px;background:linear-gradient(120deg,#65e2d0,#a99aff);color:#071018;font-weight:800;cursor:pointer}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:14px;margin:24px 0}.card{display:block;background:linear-gradient(145deg,#141f33,#0e1523);border:1px solid var(--line);border-radius:17px;padding:21px;color:var(--ink);min-height:150px}.card:hover{border-color:var(--cyan);text-decoration:none}.kicker{color:var(--cyan);font-size:.78rem;text-transform:uppercase;letter-spacing:.12em}.card p,.muted{color:var(--muted)}.tag{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:3px 9px;color:var(--muted);font-size:.78rem}.layout{display:grid;grid-template-columns:235px minmax(0,1fr);gap:42px}.sidebar{border-right:1px solid var(--line);padding-right:20px}.sidebar h3{font-size:.8rem;color:var(--muted);text-transform:uppercase}.sidebar a{display:block;padding:5px 0;color:#c3d0e5;font-size:.92rem}article{min-width:0;max-width:820px}article h1{font-size:clamp(2rem,5vw,3.5rem)}article p,article li{color:#c5d1e3}article code{background:#1a2740;border-radius:5px;padding:2px 5px}article pre{overflow:auto;background:#050812;border:1px solid var(--line);padding:16px;border-radius:12px}table{width:100%;border-collapse:collapse;display:block;overflow:auto}th,td{text-align:left;border-bottom:1px solid var(--line);padding:10px}th{color:var(--cyan)}.notice{background:#172238;border:1px solid #34445f;border-radius:14px;padding:16px;margin:20px 0}footer{border-top:1px solid var(--line);padding:25px 0 45px;color:var(--muted);font-size:.88rem}@media(max-width:760px){.layout{grid-template-columns:1fr}.sidebar{border:0;border-bottom:1px solid var(--line);padding-bottom:16px}.nav{align-items:flex-start;flex-direction:column}.hero{padding-top:40px}.search{flex-direction:column}}
"""
app, rt = fast_app(hdrs=(Style(CSS),))

def page(title, *content):
    nav = Div(A("AURA.PAPERWEB", href="/", cls="brand"),
              Div(A("Explore", href="/explore"), A("Extensions", href="/extensions"),
                  A("Sheets", href="/sheets"), A("Docs", href="/docs/index"),
                  A("Dataset", href="/docs/datasets/aura-the-auracle"), cls="navlinks"),
              cls="nav wrap")
    return Titled(title + " · AURA.PAPERWEB", Header(nav, cls="topbar"),
                  Main(Div(*content, cls="wrap")),
                  Footer(Div("AURA.PAPERWEB · The intelligence web · AURA File Ecosystem v0.1 · Evidence before execution claims.", cls="wrap")))

def cards(items):
    return Div(*[A(Div(Span(x.get("kicker", "AURA LIBRARY"), cls="kicker"),
                       H3(x["title"]), P(x["description"]),
                       Span(x.get("status", "Documentation"), cls="tag")),
                  href=x["href"], cls="card") for x in items], cls="grid")

def sidebar():
    groups = [("Start", [("Overview", "/docs/index"), ("Engines", "/docs/system/engines"),
                         ("XLSL format", "/docs/system/xlsl"), ("Pipelines", "/docs/system/pipelines")]),
              ("Reference", [("Extensions", "/extensions"), ("Sheets", "/sheets"),
                             ("Functions", "/docs/functions/core-functions"),
                             ("Dataset", "/docs/datasets/aura-the-auracle")]),
              ("Develop", [("Extension authoring", "/docs/developers/extension-authoring"),
                           ("Contributing", "/docs/developers/contributing")])]
    return Aside(*[Div(H3(group), *[A(label, href=url) for label, url in links]) for group, links in groups], cls="sidebar")

def render_doc(key):
    return NotStr(markdown.markdown(DOCS[key], extensions=["fenced_code", "tables", "toc"]))

@rt("/")
def home():
    return page("The intelligence web",
        Section(Span("AURA FILE ECOSYSTEM · v0.1", cls="eyebrow"), H1("The intelligence web."),
                P("A living index of AURA workbooks, extensions, functions, datasets, research, and computational systems.", cls="lead"),
                Form(Input(name="q", type="search", placeholder="Search extensions, sheets, functions, research…", aria_label="Search AURA.PAPERWEB"),
                     Button("Search", cls="btn"), action="/search", method="get", cls="search"), cls="hero"),
        H2("Explore the universe"),
        cards([{"title":"Extension library","description":"Explore namespaces and responsibilities.","href":"/extensions","kicker":"12 namespaces"},
               {"title":"Workbook explorer","description":"Navigate all supplied sheet concepts.","href":"/sheets","kicker":"31 sheet concepts"},
               {"title":"System architecture","description":"Understand engines, routing, and pipelines.","href":"/docs/system/engines"},
               {"title":"Research datasets","description":"Inspect schema, provenance, and validation notes.","href":"/docs/datasets/aura-the-auracle"}]),
        H2("A clear boundary between vision and reality"),
        Div(P("This implementation provides documentation browsing and local catalogue search. It does not claim that the spreadsheet engine, quantum simulator, model-training pipeline, or remote dataset ingestion is operational."),
            P("Catalogue entries distinguish documented designs from executable software."), cls="notice"))

@rt("/explore")
def explore():
    return page("Explore", H1("Explore AURA"),
        P("Browse the registered parts of the ecosystem. Status labels describe documentation maturity, not product readiness.", cls="lead"),
        cards([{"title":"Overview","description":"Master index and navigation map.","href":"/docs/index"},
               {"title":"Engine architecture","description":"Interpretation, routing, execution boundaries, and orchestration.","href":"/docs/system/engines"},
               {"title":"XLSL specification","description":"Workbook structure, compatibility, and validation.","href":"/docs/system/xlsl"},
               {"title":"Pipelines","description":"How data, AI, quantum, and visualization layers connect.","href":"/docs/system/pipelines"}]))

@rt("/extensions")
def extensions():
    return page("Extensions", H1("Extension library"),
        P("Namespaces group related capabilities. Entries are documented designs until implementation evidence is linked.", cls="lead"),
        cards([{"title":x["name"],"description":x["purpose"],"href":"/docs/extensions/"+x["slug"],"kicker":x["namespace"],"status":x["status"]} for x in CATALOG["extensions"]]))

@rt("/sheets")
def sheets():
    return page("Workbook explorer", H1("Workbook explorer"),
        P("The 31 named sheet concepts collected from the supplied brief. The source workbook was not present in this repository during implementation.", cls="lead"),
        cards([{"title":x["name"],"description":x["purpose"],"href":"/docs/sheets/"+x["slug"],"kicker":x["group"],"status":x["status"]} for x in CATALOG["sheets"]]))

@rt("/search")
def search(q: str = ""):
    query = q.strip().lower()
    results = []
    if query:
        for key, body in DOCS.items():
            if query in body.lower() or query in key.lower():
                title = next((line[2:].strip() for line in body.splitlines() if line.startswith("# ")), key)
                excerpt = next((line.strip() for line in body.splitlines() if query in line.lower() and line.strip()), "Matching documentation page.")
                results.append({"title":title,"description":excerpt[:180],"href":"/docs/"+key,"kicker":key.split("/")[0]})
    return page("Search", H1("Search the library"),
        Form(Input(name="q", type="search", value=q, placeholder="Search AURA.PAPERWEB…"),
             Button("Search", cls="btn"), action="/search", method="get", cls="search"),
        P(f"{len(results)} result(s) for “{q}”." if query else "Enter a term to search."),
        cards(results) if results else P("No matching pages yet.", cls="muted"))

@rt("/docs/{section}/{slug}")
def docs_page(section: str, slug: str):
    key = section + "/" + slug
    if key not in DOCS:
        return page("Not found", H1("Page not found"), A("Return to the library", href="/explore"))
    title = key.split("/")[-1].replace("-", " ").title()
    return page(title, Div(sidebar(), Article(render_doc(key)), cls="layout"))

@rt("/docs/{slug}")
def docs_root(slug: str):
    if slug == "index":
        return page("Documentation", Div(sidebar(), Article(render_doc("index")), cls="layout"))
    return page("Not found", H1("Page not found"), A("Open documentation", href="/docs/index"))

@rt("/api/catalog")
def api_catalog():
    return JSONResponse(CATALOG)

@rt("/health")
def health():
    return JSONResponse({"status":"ok","service":"aura-paperweb","catalog_version":CATALOG["version"]})

if __name__ == "__main__":
    serve()
