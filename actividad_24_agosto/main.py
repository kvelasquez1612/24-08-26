from fastapi import FastAPI

import models
from database import engine

from routers import auth
from routers import aprendices
from routers import compras


models.Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Sistema ADSO"
)


app.include_router(auth.router)
app.include_router(aprendices.router)
app.include_router(compras.router)