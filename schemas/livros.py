from typing import Optional,Annotated

from pydantic import BaseModel,Field

class LivroSchemas(BaseModel):
    nome: Annotated[str, Field(description="Nome do livro", examples=["Harry potter"], max_length=100)]
    preco: Annotated[float,Field(description="Preço do livro", examples=["10.00"])]

    class Config:
        orm_mode = True

class LivroSchemasResponse(LivroSchemas):
    id : Optional[int]

