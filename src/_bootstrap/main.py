import uvicorn
from fastapi import FastAPI

app = FastAPI(
    title="template projects",
    description="A simple template projects for backend built with FastAPI.",
    version="0.1.0",
)

# app.include_router

if __name__ == "__main__":
    uvicorn.run("src._bootstrap.main:app", host="127.0.0.1", port=8000, reload=True)
