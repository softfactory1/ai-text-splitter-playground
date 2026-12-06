from fastapi import APIRouter, HTTPException, status
from fastapi import Depends

from src.common.ctx import ctx_serializer, get_ctx
from src.llm.schemas import ModelChoice

router = APIRouter(prefix="", tags=["models"])

ALLOWED_MODELS = {"gpt-4o-mini", "claude-sonnet-5-5"}

@router.post("/model")
def select_model(body: ModelChoice):
    if body.model not in ALLOWED_MODELS:
        raise HTTPException(400, f"Unknown model, pick one of {sorted(ALLOWED_MODELS)}")
    return {
        "model": body.model,  # the page reads it from here
        "context_token": ctx_serializer.dumps({"model": body.model}),
    }


@router.get("/model")
def select_model(body: ModelChoice):
    if body.model not in ALLOWED_MODELS:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, f"Unknown model, pick one of {sorted(ALLOWED_MODELS)}")
    return {"context_token": ctx_serializer.dumps({"model": body.model})}


@router.post("/chat")
def chat(question: str, ctx: dict = Depends(get_ctx)):
    model = ctx["model"]
    # llm = init_chat_model(model) ...
    return {"model_used": model, "question": question}
