import sys
from pathlib import Path

import uvicorn
from fastapi import FastAPI

from session_based_auth.src.api.v1.handlers.auth_handlers import auth_router

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

app = FastAPI(
    title="session based auth project",
    description="A simple project for backend built session based auth with FastAPI.",
    version="0.1.0",
)

app.include_router(auth_router)

if __name__ == "__main__":
    uvicorn.run("bootstrap.main:app", host="127.0.0.1", port=8000, reload=True)
