from fastapi import APIRouter, HTTPException, status

from src.integrations.swagger_ui.depends import TAB_ID_DEPENDENCY
from src.apps.llm.schemas import ModelChoice


router = APIRouter(prefix="", tags=["models"])

ALLOWED_MODELS = {"gpt-4o-mini", "claude-sonnet-5-5"}

MODELS: dict[str, str] = {}  # can be store in Redis or Database


@router.post("/model")
def select_model(body: ModelChoice, tab_id: TAB_ID_DEPENDENCY):
    if body.model not in ALLOWED_MODELS:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Unknown model, pick one of {sorted(ALLOWED_MODELS)}")
    MODELS[tab_id] = body.model
    return {"model": body.model}


@router.post("/chat")
def chat(question: str,  tab_id: TAB_ID_DEPENDENCY):
    model = MODELS[tab_id]
    # llm = init_chat_model(model) ...
    return {"model_used": model, "question": question}
