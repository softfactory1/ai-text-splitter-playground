from fastapi import FastAPI

from src.integrations.swagger_ui.middleware import SwaggerUIMiddleware
from src.apps.llm.router import router
from src.apps.llm.settings import Settings

app = FastAPI(title=Settings.TITLE, version="1.0")
app.include_router(router)
app.add_middleware(SwaggerUIMiddleware)  # noqa
