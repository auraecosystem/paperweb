"""Configured, server-side bridge to the companion Aura.paperweb API.

Set AURA_PAPERWEB_API_URL to the base URL of the deployed companion service.
No remote host is contacted when the variable is unset.
"""
from __future__ import annotations

import os
from urllib.parse import urlsplit

import httpx
from fasthtml.common import A, Button, Div, H1, H2, Input, Main, P, Script, Titled
from starlette.requests import Request
from starlette.responses import JSONResponse, Response

MAX_UPLOAD_BYTES = 32 * 1024 * 1024
TIMEOUT = httpx.Timeout(12.0, connect=4.0)


def configured_service_url() -> str | None:
    """Return a validated operator-configured service URL, or None."""
    raw = os.getenv("AURA_PAPERWEB_API_URL", "").strip()
    if not raw:
        return None
    try:
        parsed = urlsplit(raw)
        # Accessing .port also validates malformed port values.
        _ = parsed.port
    except ValueError:
        return None
    if (
        parsed.scheme not in {"http", "https"}
        or not parsed.netloc
        or parsed.username
        or parsed.password
        or parsed.query
        or parsed.fragment
    ):
        return None
    return raw.rstrip("/")


async def service_request(path: str, *, method: str = "GET", params=None, files=None):
    base = configured_service_url()
    if not base:
        return None
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=False) as client:
        return await client.request(method, base + path, params=params, files=files)


def _service_unavailable():
    return JSONResponse(
        {"error": "companion_service_unavailable", "message": "The companion API is not configured or is temporarily unavailable."},
        status_code=503,
    )


async def _proxy_json(path: str, *, params=None):
    try:
        upstream = await service_request(path, params=params)
    except httpx.HTTPError:
        return _service_unavailable()
    if upstream is None:
        return JSONResponse(
            {"error": "service_not_configured", "message": "Set AURA_PAPERWEB_API_URL to enable the companion service."},
            status_code=503,
        )
    try:
        payload = upstream.json()
    except ValueError:
        return JSONResponse({"error": "invalid_companion_response"}, status_code=502)
    return JSONResponse(payload, status_code=upstream.status_code)


async def _proxy_upload(request: Request, path: str, expected_suffix: str):
    content_length = request.headers.get("content-length")
    if content_length:
        try:
            if int(content_length) > MAX_UPLOAD_BYTES + 1_048_576:
                return JSONResponse({"error": "Upload exceeds the portal request size limit."}, status_code=413)
        except ValueError:
            return JSONResponse({"error": "Invalid Content-Length header."}, status_code=400)
    try:
        form = await request.form()
    except Exception:
        return JSONResponse({"error": "Expected a multipart/form-data upload."}, status_code=400)
    upload = form.get("workbook")
    if upload is None or not hasattr(upload, "read") or not hasattr(upload, "filename"):
        return JSONResponse({"error": "Provide a workbook in the 'workbook' field."}, status_code=400)
    filename = str(upload.filename or "").replace("\\", "/").rsplit("/", 1)[-1]
    if not filename.lower().endswith(expected_suffix):
        await upload.close()
        return JSONResponse({"error": f"Only {expected_suffix} files are supported."}, status_code=415)
    try:
        data = await upload.read(MAX_UPLOAD_BYTES + 1)
    finally:
        await upload.close()
    if len(data) > MAX_UPLOAD_BYTES:
        return JSONResponse({"error": "Upload exceeds the portal size limit."}, status_code=413)
    try:
        upstream = await service_request(
            path,
            method="POST",
            files={"workbook": (filename, data, getattr(upload, "content_type", None) or "application/octet-stream")},
        )
    except httpx.HTTPError:
        return _service_unavailable()
    if upstream is None:
        return JSONResponse(
            {"error": "service_not_configured", "message": "Set AURA_PAPERWEB_API_URL to enable the companion service."},
            status_code=503,
        )
    content_type = upstream.headers.get("content-type", "application/octet-stream")
    if "json" in content_type:
        try:
            return JSONResponse(upstream.json(), status_code=upstream.status_code)
        except ValueError:
            return JSONResponse({"error": "invalid_companion_response"}, status_code=502)
    headers = {}
    disposition = upstream.headers.get("content-disposition")
    if disposition and path.endswith("/import"):
        headers["Content-Disposition"] = 'attachment; filename="aura-workbook.xlsl"'
    return Response(upstream.content, status_code=upstream.status_code, media_type=content_type, headers=headers)


def service_page():
    script = """
(async function(){
  const state=document.getElementById('service-state');
  const search=document.getElementById('service-search');
  const results=document.getElementById('service-results');
  const file=document.getElementById('workbook-file');
  const output=document.getElementById('workbook-output');
  const status=(message)=>{state.textContent=message;};
  async function check(){
    status('Checking companion API…');
    try{
      const response=await fetch('/api/service/health');
      const data=await response.json();
      if(!response.ok) throw new Error(data.message||data.error||'Service unavailable');
      status('Connected · '+(data.service||'Aura.paperweb')+' · '+data.status);
    }catch(error){status('Not connected · '+error.message);}
  }
  document.getElementById('service-check').addEventListener('click',check);
  document.getElementById('service-search-button').addEventListener('click',async()=>{
    results.replaceChildren();
    const q=search.value.trim();
    if(!q){results.textContent='Enter a search term.';return;}
    try{
      const response=await fetch('/api/service/search?q='+encodeURIComponent(q));
      const data=await response.json();
      if(!response.ok) throw new Error(data.message||data.error||'Search unavailable');
      const items=data.results||[];
      if(!items.length){results.textContent='No matching companion catalogue records.';return;}
      for(const item of items){
        const row=document.createElement('article');
        const title=document.createElement('strong');title.textContent=item.title||'Untitled';
        const detail=document.createElement('p');detail.textContent=[item.kind,item.status,item.description].filter(Boolean).join(' · ');
        row.append(title,detail);results.append(row);
      }
    }catch(error){results.textContent=error.message;}
  });
  async function upload(action){
    output.replaceChildren();
    const selected=file.files&&file.files[0];
    if(!selected){output.textContent='Choose a workbook first.';return;}
    const suffix=action==='import'?'.xlsx':'.xlsl';
    if(!selected.name.toLowerCase().endsWith(suffix)){output.textContent='Choose a '+suffix+' file for this action.';return;}
    const body=new FormData();body.append('workbook',selected);
    output.textContent=action==='import'?'Importing XLSX…':'Inspecting XLSL…';
    try{
      const response=await fetch('/api/service/workbooks/'+action,{method:'POST',body});
      const type=response.headers.get('content-type')||'';
      if(!response.ok||type.includes('json')){
        const data=await response.json();
        if(!response.ok) throw new Error(data.message||data.error||'Workbook request failed');
        if(action==='inspect'){
          output.replaceChildren();
          const heading=document.createElement('p');
          heading.textContent='Valid XLSL '+data.format_version+' · '+data.sheet_count+' sheet(s)';
          output.append(heading);
          for(const sheet of data.sheets||[]){
            const section=document.createElement('section');
            const title=document.createElement('h3');title.textContent=sheet.name;
            const table=document.createElement('table');
            for(const row of sheet.preview_rows||[]){
              const tr=document.createElement('tr');
              for(const value of row){const td=document.createElement('td');td.textContent=value==null?'':String(value);tr.append(td);}
              table.append(tr);
            }
            section.append(title,table);output.append(section);
          }
          return;
        }
      }
      if(action==='import'){
        const blob=await response.blob();
        const url=URL.createObjectURL(blob);
        const link=document.createElement('a');link.href=url;link.download='aura-workbook.xlsl';link.textContent='Download converted XLSL workbook';
        output.replaceChildren(link);
      }
    }catch(error){output.textContent=error.message;}
  }
  document.getElementById('workbook-import').addEventListener('click',()=>upload('import'));
  document.getElementById('workbook-inspect').addEventListener('click',()=>upload('inspect'));
  await check();
})();
"""
    return Titled(
        "Companion service · AURA.PAPERWEB",
        Main(
            A("← Back to AURA.PAPERWEB", href="/"),
            H1("Connected workbook service"),
            P("This portal connects to the separate Aura.paperweb API through a server-side bridge. Configure AURA_PAPERWEB_API_URL on the portal deployment to enable it."),
            Div("Checking service configuration…", id="service-state", cls="notice", aria_live="polite"),
            Button("Check connection", id="service-check"),
            H2("Search the companion catalogue"),
            Div(Input(id="service-search", type="search", placeholder="Search extensions, sheets, and documentation"), Button("Search", id="service-search-button")),
            Div(id="service-results", aria_live="polite"),
            H2("Workbook tools"),
            P("Convert an XLSX workbook to the proposed XLSL package, or inspect an existing XLSL package. Inspection is read-only; formulas and embedded code are not executed."),
            Input(id="workbook-file", type="file", accept=".xlsx,.xlsl"),
            Div(Button("Import XLSX → XLSL", id="workbook-import"), Button("Inspect XLSL", id="workbook-inspect")),
            Div(id="workbook-output", aria_live="polite"),
            Script(script),
        ),
    )


def register_service_routes(rt):
    @rt("/service")
    def companion_service_page():
        return service_page()

    @rt("/api/service/health")
    async def companion_health():
        return await _proxy_json("/api/health")

    @rt("/api/service/catalog")
    async def companion_catalog():
        return await _proxy_json("/api/catalog")

    @rt("/api/service/search")
    async def companion_search(q: str = ""):
        if len(q) > 200:
            return JSONResponse({"error": "Query must be 200 characters or fewer."}, status_code=400)
        return await _proxy_json("/api/search", params={"q": q})

    @rt("/api/service/workbooks/import", methods=["POST"])
    async def companion_import(request: Request):
        return await _proxy_upload(request, "/api/workbooks/import", ".xlsx")

    @rt("/api/service/workbooks/inspect", methods=["POST"])
    async def companion_inspect(request: Request):
        return await _proxy_upload(request, "/api/workbooks/inspect", ".xlsl")
