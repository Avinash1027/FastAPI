from fastapi import FastAPI
from src.books.routes import router
from src.auth.routes import auth_router
from contextlib import asynccontextmanager
from src.db.main import init_db
@asynccontextmanager
async def life_span(app: FastAPI):
    print(f"Server is starting ....")
    #The code here will run when server starts
    await init_db() # Used for initializing 
    yield
    #The code here will run when server stops
    print(f"Server has been stopped")

version="v1"
app=FastAPI(
    title="Bookly",
    description="A REST API for a book review web service",
    version=version,
    lifespan=life_span
)
app.include_router(router, prefix=f"/api/{version}/books", tags=['books'])

app.include_router(auth_router, prefix=f"/api/{version}/auth", tags=['auth'])