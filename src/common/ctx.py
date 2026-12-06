from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from src.common.settings import Settings

ctx_serializer = URLSafeTimedSerializer(Settings.CTX_SECRET, salt="client-ctx")
_ctx_header = APIKeyHeader(name="X-Client-Context", auto_error=False)


def get_ctx(token: str | None = Security(_ctx_header)) -> dict:
    if not token:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Call POST /model, then paste the token into Authorize")
    try:
        return ctx_serializer.loads(token, max_age=3600)
    except SignatureExpired:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Context expired")
    except BadSignature:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid context")

# ctx_header = APIKeyHeader(
#     name="X-Client-Context",
#     scheme_name="ClientContext",  # Swagger UI refers to this name
#     auto_error=False,
# )
