from api.v1.endpoint import livros
from fastapi import APIRouter

api_router = APIRouter()
api_router.include_router(livros.router, prefix="/livros", tags=["livros"])
