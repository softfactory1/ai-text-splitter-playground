from fastapi import FastAPI

from src.llm.router import router


app = FastAPI(title="Models API", version="1.0", docs_url=None)
app.include_router(router)
