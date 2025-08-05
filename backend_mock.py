
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/summarize")
async def summarize():
    return {
        "summary": "This is a MOCK summary of the executive order for offline testing."
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
