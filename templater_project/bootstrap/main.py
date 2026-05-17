import sys
from pathlib import Path

import uvicorn
from fastapi import FastAPI

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

app = FastAPI(
    title="Template Project",
    description="A universal template for backend projects built with FastAPI.",
    version="0.1.0",
)

# Register routers here:
# app.include_router(...)

if __name__ == "__main__":
    uvicorn.run("bootstrap.main:app", host="127.0.0.1", port=8000, reload=True)
