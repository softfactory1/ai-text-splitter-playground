from typing import Any
from urllib.parse import quote, unquote

from fastapi import Response, Request


def set_value_as_cookie(response: Response, name: str, value: Any) -> None:
    response.set_cookie(
        name,
        quote(str(value)),
        httponly=False,  # JS must be able to read it
        samesite="lax",
        path="/",
    )

def get_value_from_cookie(request: Request, name: str) -> str | None:
    raw = request.cookies.get(name)
    return unquote(raw) if raw else None