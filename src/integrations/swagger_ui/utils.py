from urllib.parse import quote, unquote

from fastapi import FastAPI, Response, Request

from src.integrations.swagger_ui.constants import SWAGGER_TITLE_COOKIE_NAME


def set_swagger_ui_title(response: Response, app: FastAPI, title: str) -> None:
    response.set_cookie(
        SWAGGER_TITLE_COOKIE_NAME,
        quote(f"{app.title} - {title}"),
        httponly=False,  # JS must be able to read it
        samesite="lax",
        path="/",
    )


def get_swagger_ui_title(request: Request) -> str | None:
    raw = request.cookies.get(SWAGGER_TITLE_COOKIE_NAME)
    return unquote(raw) if raw else None
