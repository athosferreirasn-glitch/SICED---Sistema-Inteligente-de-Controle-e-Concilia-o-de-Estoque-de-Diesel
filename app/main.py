from fastapi import FastAPI
from backend.app.api.routes.geral import router

app = FastAPI()

app.include_router(router=router)