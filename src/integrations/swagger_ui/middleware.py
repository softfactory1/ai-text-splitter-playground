from fastapi.openapi.docs import get_swagger_ui_html
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import HTMLResponse
from starlette.types import ASGIApp

from src.integrations.swagger_ui.settings import Settings

_PLACEHOLDER = "__REQUEST_INTERCEPTOR__"
_TAB_ID_PLACEHOLDER = "__TAB_ID__"
_REQ_INTERCEPTOR_JS = """
(req) => {
  req.headers["__TAB_ID__"] = sessionStorage.tabId ??= crypto.randomUUID();
  return req;
}
"""

class TabIDMiddleware(BaseHTTPMiddleware):

    def __init__(
        self,
        app: ASGIApp,  # required first positional arg
        *,
        header_name: str = Settings.TAB_ID_HEADER,
        enabled: bool = Settings.TAB_ID_ENABLED,
    ) -> None:
        super().__init__(app)
        self.header_name = header_name
        self.enabled = enabled

    async def dispatch(self, request, call_next):
        if not self.enabled:
            return await call_next(request)

        app = request.app

        if not app.docs_url or not request.url.path.endswith(app.docs_url):
            return await call_next(request)

        root_path = request.scope.get("root_path", "").rstrip("/")

        page = get_swagger_ui_html(
            openapi_url=f"{root_path}{app.openapi_url}",
            title=app.title,
            swagger_ui_parameters={
                **(app.swagger_ui_parameters or {}),
                "requestInterceptor": _PLACEHOLDER,
            },
        )

        html = page.body.decode()
        html = html.replace(f'"{_PLACEHOLDER}"', _REQ_INTERCEPTOR_JS).replace(_TAB_ID_PLACEHOLDER, self.header_name)

        return HTMLResponse(html, status_code=page.status_code)
