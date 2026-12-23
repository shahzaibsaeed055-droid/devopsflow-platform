
from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import Gauge, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI(
    title="DevOpsFlow Platform API",
    description="API for the DevOpsFlow CI/CD and monitoring platform",
    version="1.0.0"
)

# Prometheus metric to track application availability
APP_UP = Gauge(
    "devopsflow_app_up",
    "Application availability status"
)

APP_UP.set(1)


@app.get("/")
def root():
    return {
        "message": "Welcome to DevOpsFlow Platform",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/info")
def info():
    return {
        "application": "DevOpsFlow Platform",
        "version": "1.0.0",
        "description": "Automated CI/CD and observability platform"
    }


@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    return PlainTextResponse(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )
