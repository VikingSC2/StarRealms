from passlib.hash import pbkdf2_sha256
from ..schemas.user_schemas import UserCreate

from typing import Optional
from datetime import datetime, timedelta

from jose import jwt, JWTError
from passlib.context import CryptContext

from ..core.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# -------- Пароли --------


def hash_password(plain_password: str) -> str:
    """Преобразовать сырой пароль в безопасный хеш."""
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str) -> str:
    """Проверить, соответствует ли сырой пароль сохранённому хешу."""
    return pwd_context.verify(plain_password)


# -------- JWT-токены --------

def create_acsses_token(
        subject: str | int,
        expires_delta: Optional[timedelta] | None
) -> str:
    """
    Создать JWT-токен для указанного субъекта (обычно user_id).

    subject попадает в claim 'sub'.
    """
    if expires_delta is None:
        expires_delta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {
        "sub": str(subject),
        "exp": datetime.utcnow() + expires_delta,
    }

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
    )
    return payload
