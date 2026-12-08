from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import ALLOW_ORIGIN
from app.routers import github, contact

app = FastAPI(title="포트폴리오 API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in ALLOW_ORIGIN.split(",")],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.include_router(github.router)
app.include_router(contact.router)      # 8.8절에서 작성


@app.get("/api/health")
def health():
    return {"status": "ok"}
