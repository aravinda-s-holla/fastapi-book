import uuid
from datetime import datetime, timedelta, timezone
from jose import jwt


JWT_ALOGRITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 24 * 60  # 24 hours
JWT_SECRET_KEY = "superrrrrrrrrr"


def create_access_token(subject: str, scope: str = "user") -> str:
    now = datetime.now(tz=timezone.utc)

    payload = {
        "sub": subject,
        "scope": scope,
        "iat": now,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
        "iss": "eventhub-api",
        "jti": str(uuid.uuid4()),
    }

    token = jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALOGRITHM)
    return token

