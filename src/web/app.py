from __future__ import annotations

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from ..utils.config import settings
from .routes import config as config_routes
from .routes import prompts as prompts_routes
from .routes import runs as runs_routes

app = FastAPI(title="Prompt Test Lab", version="0.1.0")


@app.get("/", response_class=HTMLResponse)
async def index() -> HTMLResponse:
    # Отдаём статический dashboard
    with open("src/web/static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())


# Маршруты API
app.include_router(config_routes.router, prefix="/api/config", tags=["config"])
app.include_router(prompts_routes.router, prefix="/api", tags=["data"])
app.include_router(runs_routes.router, prefix="/api", tags=["run"])

# Статика (если понадобится фронтенд)
app.mount("/static", StaticFiles(directory="src/web/static"), name="static")
