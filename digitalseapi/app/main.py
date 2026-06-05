from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.infra.db import init_db
from app.infra.config import settings
from app.routers import main_router

app = FastAPI(
    title="DigitalSE",
    version="0.1.15-rc0.2",
    description="Historical document management system with OCR data extraction",
)

allow_origin = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:8000",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origin,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=False,
)

app.include_router(main_router)

@app.on_event("startup")
def on_startup():
    init_db()