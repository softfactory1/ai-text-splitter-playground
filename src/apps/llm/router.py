from fastapi import APIRouter, HTTPException, status, Response, Request

from src.apps.llm.providers.cookies import set_provider_name_as_cookie
from src.apps.llm.providers.enums import LLMProvider
from apps.llm.models.cookies import set_model_name_as_cookie, get_model_name_from_cookie
from apps.llm.models.schemas import ModelChoice
from src.integrations.swagger_ui.utils import set_swagger_ui_title


router = APIRouter(prefix="", tags=["models"])

ALLOWED_MODELS = {"gpt-4o-mini", "claude-sonnet-5-5"}

MODELS: dict[str, str] = {}  # can be store in Redis or Database


@router.post("/provider")
def select_provider(response: Response, provider: LLMProvider):
    set_provider_name_as_cookie(response, provider)
    return {"model": provider}


@router.post("/model")
def select_model(request: Request, response: Response, body: ModelChoice):
    if body.model not in ALLOWED_MODELS:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Unknown model, pick one of {sorted(ALLOWED_MODELS)}")

    set_model_name_as_cookie(response, body.model)
    set_swagger_ui_title(response, f"{request.app} - {body.model}")
    return {"model": body.model}


@router.post("/chat")
def chat(request: Request, question: str):
    model = get_model_name_from_cookie(request)
    return {"model_used": model, "question": question}
