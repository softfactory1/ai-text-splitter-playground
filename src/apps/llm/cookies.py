from urllib.parse import quote, unquote

from fastapi import Response, Request

from src.apps.llm.constants import MODEL_COOKIE_NAME

def set_model_name_as_cookie(response: Response, model_name: str) -> None:
    response.set_cookie(
        MODEL_COOKIE_NAME,
        quote(model_name),
        httponly=False,  # JS must be able to read it
        samesite="lax",
        path="/",
    )

def get_model_name_from_cookie(request: Request) -> str | None:
    raw = request.cookies.get(MODEL_COOKIE_NAME)
    return unquote(raw) if raw else None
