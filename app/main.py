import os

from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.staticfiles import StaticFiles
from swagger_ui_bundle import swagger_ui_path

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "development")

app = FastAPI(
    title="Complete DevOps Platform API",
    description="A containerized application for an end-to-end DevOps platform.",
    version=APP_VERSION,
    docs_url=None,
    redoc_url=None,
)

# Keep the schema compatible with the installed Swagger UI renderer.
app.openapi_version = "3.0.3"

app.mount(
    "/static",
    StaticFiles(directory=str(swagger_ui_path)),
    name="static",
)

@app.get("/", tags=["General"])
def root():
    return {
        "message": "Welcome to the Complete DevOps Platform",
        "application": "complete-devops-platform",
        "version": APP_VERSION,
        "environment": APP_ENV,
    }

@app.get("/health", tags=["Health"])
def health():
    return {"status": "healthy", "version": APP_VERSION}

@app.get("/ready", tags=["Health"])
def readiness():
    return {
        "status": "ready",
        "application": "complete-devops-platform",
    }

@app.get("/api/v1/info", tags=["Information"])
def application_info():
    return {
        "name": "complete-devops-platform",
        "version": APP_VERSION,
        "environment": APP_ENV,
        "framework": "FastAPI",
    }

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - Swagger UI",
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css",
        swagger_favicon_url="",
    )
