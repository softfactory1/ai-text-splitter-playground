from src.common.router import router as root_router
from src.llm.app import app as models_app
from libs.extensions.app import ExtendedFastAPI


app = ExtendedFastAPI(title="AI text splitter playground")#, docs_url=None)

app.include_router(root_router)
app.mount("/models", models_app)
app.updated_sub_app_links_description()
