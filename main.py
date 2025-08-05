from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SummarizeRequest(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "Backend is running successfully."}

@app.post("/summarize")
async def summarize(req: SummarizeRequest):
    # Placeholder summarization logic
    text = req.text
    summary = f"Summary of input: {text[:50]}..."
    return {"summary": summary}
