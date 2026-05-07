from fastapi import Depends, APIRouter, HTTPException, status
from sqlalchemy.orm import Session
from ...models.user_model import User
from ...schemas.user_schemas import UserRead, UserCreate
from ..deps import get_db
from ...schemas.auth import LoginRequest, TokenResponse
from ...core.security import verify_password, create_acsses_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead)
def register_user(
        data: UserCreate,
        db: Session = Depends(get_db),
) -> User:
    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists",
        )

    user = User(
        email=data.email,
        nickname=data.nickname,
        hashed_password=data.password
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.post("/login", response_model=TokenResponse)
def login(
        data: LoginRequest,
        db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    if not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    access_token = create_acsses_token(subject=user.id)

    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
    )
