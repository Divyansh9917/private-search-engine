from fastapi import FastAPI
from app.api.routes import health,search
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app=FastAPI(
    title=settings.APP_NAME,
    description="A privacy-preserving web search engine",
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"]
)

app.include_router(health.router,prefix="/api/v1")
app.include_router(search.router,prefix="/api/v1")

@app.get("/")
def home():
    return {
        "message":"Welcome to Private Search Engine",
        "status":"Running"
    }

