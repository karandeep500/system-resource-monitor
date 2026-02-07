from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="System Resource Monitor")

app.include_router(router)