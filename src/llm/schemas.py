from pydantic import BaseModel


class ModelChoice(BaseModel):
    model: str
