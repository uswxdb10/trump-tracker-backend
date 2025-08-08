from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Allow your live frontend + local dev
ALLOWED_ORIGINS = [
    "https://trump-tracker-frontend-v7i8.vercel.app",  # <-- Vercel prod (update if your domain changed)
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"message": "Backend is running successfully."}

# Simple mock summarizer
@app.post("/summarize")
async def summarize(payload: dict):
    text = (payload or {}).get("text", "")
    short = (text or "").strip()[:80]
    return {"summary": f"Summary of input: {short}..."}

# Federal Register → latest Trump EOs
FEDREG_URL = (
    "https://www.federalregister.gov/api/v1/documents.json"
    "?conditions[presidential_document_type][]=executive_order"
    "&conditions[president]=donald-trump"
    "&per_page=10&order=newest"
)

@app.get("/executive-orders")
def get_executive_orders():
    try:
        r = requests.get(FEDREG_URL, timeout=15)
        r.raise_for_status()
        data = r.json()
        items = []
        for d in data.get("results", []):
            items.append({
                "document_number": d.get("document_number"),
                "title": d.get("title"),
                "publication_date": d.get("publication_date"),
                "abstract": d.get("abstract"),
                "html_url": d.get("html_url"),
                "pdf_url": d.get("pdf_url"),
            })
        return {"results": items}
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Federal Register error: {e}")
