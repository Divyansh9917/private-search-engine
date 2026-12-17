from fastapi import FastAPI

app=FastAPI(
    title="Private Search Engine",
    description="Privacy-focused web search engine API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message":"Welcome to Private Search Engine",
        "status":"Running"
    }

@app.get("/health")
def health():
    return {
        "status":"healthy"
    }