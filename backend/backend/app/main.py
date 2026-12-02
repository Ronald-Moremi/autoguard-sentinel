
from fastapi import FastAPI


app = FastAPI(
    title="AutoGuard Sentinel API",
    description=(
        "Backend API for the AutoGuard Sentinel "
        "intelligent transportation ecosystem."
    ),
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to AutoGuard Sentinel",
        "status": "operational"
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "ok",
        "service": "autoguard-sentinel-api"
    }
