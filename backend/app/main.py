from fastapi import FastAPI, HTTPException
from .database import init_db
from contextlib import asynccontextmanager
from .config import settings

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan, title='TOC Demo System')

@app.get("/")
def root(): 
    return {"Store": settings.APP_NAME, "System Version": settings.APP_VERSION}
