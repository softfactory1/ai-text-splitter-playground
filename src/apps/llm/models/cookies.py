from fastapi import Response, Request

from src.libs.cookies import set_value_as_cookie, get_value_from_cookie
from apps.llm.models.constants import MODEL_COOKIE_NAME


def set_model_name_as_cookie(response: Response, model_name: str) -> None:
    set_value_as_cookie(response, MODEL_COOKIE_NAME, model_name)


def get_model_name_from_cookie(request: Request) -> str | None:
    return get_value_from_cookie(request, MODEL_COOKIE_NAME)
