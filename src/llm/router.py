from typing import Annotated

from fastapi import APIRouter, HTTPException, status, Header, Cookie
from fastapi import Depends, Response, Request
from fastapi.openapi.docs import get_swagger_ui_html
from starlette.responses import HTMLResponse

from src.llm.schemas import ModelChoice


router = APIRouter(prefix="", tags=["models"])

ALLOWED_MODELS = {"gpt-4o-mini", "claude-sonnet-5-5"}

MODELS: dict[str, str] = {}  # can be store in Redis or Database


@router.post("/model")
def select_model(body: ModelChoice, x_tab_id: Annotated[str, Header(include_in_schema=False)]):
    if body.model not in ALLOWED_MODELS:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Unknown model, pick one of {sorted(ALLOWED_MODELS)}")
    MODELS[x_tab_id] = body.model
    return {"model": body.model}


@router.post("/chat")
def chat(question: str,  x_tab_id: Annotated[str, Header(include_in_schema=False)]):#, ctx: dict = Depends(get_ctx),):
    model = MODELS[x_tab_id]
    # llm = init_chat_model(model) ...
    return {"model_used": model, "question": question}


REQ_INTERCEPTOR_JS = """(req) => {
  req.headers["X-Tab-ID"] = sessionStorage.tabId ??= crypto.randomUUID();
  return req;
}"""

PLACEHOLDER = "__REQUEST_INTERCEPTOR__"


@router.get("/docs", include_in_schema=False)
def swagger_ui(request: Request) -> HTMLResponse:
    app = request.app
    root_path = request.scope.get("root_path", "").rstrip("/")

    page = get_swagger_ui_html(
        openapi_url=f"{root_path}{app.openapi_url}",
        title=app.title,
        swagger_ui_parameters={
            **(app.swagger_ui_parameters or {}),
            "requestInterceptor": PLACEHOLDER,  # rendered as "requestInterceptor": "__REQUEST_INTERCEPTOR__"
        },
    )

    html = page.body.decode()
    html = html.replace(f'"{PLACEHOLDER}"', REQ_INTERCEPTOR_JS)
    return HTMLResponse(html)
