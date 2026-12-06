from fastapi import FastAPI

from src.common.router import router as root_router
from src.llm.app import app as models_app

app = FastAPI(title="AI text splitter playground")#, docs_url=None)  # we serve /docs ourselves


app.include_router(root_router)
app.mount("/models", models_app)
