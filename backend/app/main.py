from fastapi import FastAPI
from .core.config import PROJECT_NAME, API_V1  # или .core.config, если использовать относительный импорт
from .db.session import engine
from .db.base import Base
from .models.user_model import User
from fastapi import FastAPI

from .core.config import PROJECT_NAME
from .db.session import engine
from .db.base import Base
from .api.v1.auth import router as auth_router


from fastapi import FastAPI


app = FastAPI(title=PROJECT_NAME)


Base.metadata.create_all(bind=engine)


app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
def read_root():
    return {"message": "StarRealms backend is running"}


