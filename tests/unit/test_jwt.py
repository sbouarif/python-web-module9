from datetime import datetime, timedelta, timezone

import jwt
import pytest

from app.core.jwt import create_access_token, verify_access_token


def test_create_and_verify_token(monkeypatch):
    monkeypatch.setenv("JWT_SECRET_KEY", "unit-test-secret-at-least-32-bytes-long")
    token = create_access_token(42)
    assert verify_access_token(token) == 42


def test_invalid_token(monkeypatch):
    monkeypatch.setenv("JWT_SECRET_KEY", "unit-test-secret-at-least-32-bytes-long")
    with pytest.raises(jwt.InvalidTokenError):
        verify_access_token("not.a.valid.token")


def test_expired_token(monkeypatch):
    monkeypatch.setenv("JWT_SECRET_KEY", "unit-test-secret-at-least-32-bytes-long")
    token = jwt.encode(
        {
            "sub": "42",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
        },
        "unit-test-secret-at-least-32-bytes-long",
        algorithm="HS256",
    )
    with pytest.raises(jwt.ExpiredSignatureError):
        verify_access_token(token)
