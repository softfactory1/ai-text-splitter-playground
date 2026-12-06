from fastapi import APIRouter
from starlette.responses import HTMLResponse

router = APIRouter(prefix="", tags=["common"])


# @router.get("/docs", include_in_schema=False)
# def swagger_ui() -> HTMLResponse:
#     return HTMLResponse(
#         SWAGGER_HTML.replace("__TITLE__", app.title).replace("__OPENAPI_URL__", app.openapi_url)
#     )


@router.get("/health")
async def health():
    return {"status": "ok"}
