from fastapi import Response, Request

from src.apps.llm.providers.constants import LLM_PROVIDER_COOKIE_NAME
from src.apps.llm.providers.enums import LLMProvider
from src.libs.cookies import set_value_as_cookie, get_value_from_cookie



def set_provider_name_as_cookie(response: Response, model_name: LLMProvider) -> None:
    set_value_as_cookie(response, LLM_PROVIDER_COOKIE_NAME, model_name.value)


def get_provider_name_from_cookie(request: Request) -> str | None:
    return get_value_from_cookie(request, LLM_PROVIDER_COOKIE_NAME)
