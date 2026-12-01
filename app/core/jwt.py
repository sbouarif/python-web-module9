import os
from datetime import datetime, timedelta, timezone

import jwt


def create_access_token(user_id: int) -> str:
    secret = os.environ["JWT_SECRET_KEY"]
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
    }
    return jwt.encode(payload, secret, algorithm="HS256")


def verify_access_token(token: str) -> int:
    secret = os.environ["JWT_SECRET_KEY"]
    payload = jwt.decode(token, secret, algorithms=["HS256"])
    return int(payload["sub"])
