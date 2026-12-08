from fastapi.openapi.docs import get_swagger_ui_html
import json
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import HTMLResponse
from starlette.types import ASGIApp

from src.integrations.swagger_ui.constants import SWAGGER_TITLE_COOKIE_NAME


_UPDATE_TITLE_JS = f"""
<script>
  (() => {{
    const COOKIE_NAME = {json.dumps(SWAGGER_TITLE_COOKIE_NAME)};

    const readCookie = (name) => {{
      const hit = document.cookie.split("; ").find(c => c.startsWith(name + "="));
      return hit ? decodeURIComponent(hit.slice(name.length + 1)) : null;
    }};

    window.__setSwaggerTitle = () => {{
      const newTitle = readCookie(COOKIE_NAME);
      if (!newTitle) return;

      // 3. change the page title (only the text node; keep the version badges)
      const node = document.querySelector("hgroup.main h1.title")?.firstChild;
      if (node?.nodeType === Node.TEXT_NODE && node.nodeValue.trim() !== newTitle) {{
        node.nodeValue = newTitle;
      }}
      if (document.title !== newTitle) document.title = newTitle;
    }};

    // Swagger renders asynchronously and may re-render, so keep re-applying
    new MutationObserver(window.__setSwaggerTitle)
      .observe(document.body, {{ childList: true, subtree: true }});
    window.__setSwaggerTitle();
  }})();
</script>
"""

_RES_PLACEHOLDER = "__RESPONSE_INTERCEPTOR__"
_RES_UPDATE_TITLE_JS = """
(res) => { window.__setSwaggerTitle?.(); return res; }
"""

class SwaggerUIMiddleware(BaseHTTPMiddleware):

    def __init__(
        self,
        app: ASGIApp,  # required first positional arg
    ) -> None:
        super().__init__(app)

    async def dispatch(self, request, call_next):
        app = request.app

        if not app.docs_url or not request.url.path.endswith(app.docs_url):
            return await call_next(request)

        root_path = request.scope.get("root_path", "").rstrip("/")

        swagger_ui_parameters = {
            **(app.swagger_ui_parameters or {}),
            "responseInterceptor":_RES_PLACEHOLDER,
        }
        page = get_swagger_ui_html(
            openapi_url=f"{root_path}{app.openapi_url}",
            title=app.title,
            swagger_ui_parameters=swagger_ui_parameters,
        )

        html = page.body.decode()
        html = html.replace(
            f'"{_RES_PLACEHOLDER}"', _RES_UPDATE_TITLE_JS
        ).replace("</body>", f"{_UPDATE_TITLE_JS}</body>", 1)
        return HTMLResponse(html, status_code=page.status_code)
