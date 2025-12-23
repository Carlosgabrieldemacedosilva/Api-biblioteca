from core.configs import settings
from sqlalchemy import Column, Integer, String,Float
from sqlalchemy.orm import mapped_column, Mapped


class LivroModel(settings.DBModel):
    __tablename__ = "TAB_LIVROS"
    
    id: Mapped[int] = mapped_column(Integer,primary_key=True, autoincrement=True)
    nome: Mapped[str]= mapped_column(String(100))
    preco: Mapped[float] = mapped_column(Float(12,3))

