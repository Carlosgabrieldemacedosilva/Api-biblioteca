from typing import List

from fastapi import APIRouter
from fastapi import status
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Response


from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from models._all_models import LivroModel
from schemas.livros import LivroSchemas,LivroSchemasResponse
from core.deps import get_session


router = APIRouter()

@router.post('/', status_code = status.HTTP_201_CREATED, response_model = LivroSchemasResponse )
async def post_livro(livro: LivroSchemas, db: AsyncSession = Depends(get_session)):
    novo_livro = LivroModel(nome=livro.nome, preco=livro.preco)
    
    db.add(novo_livro)
    
    await db.commit()
    
    return novo_livro


@router.get('/', response_model=List[LivroSchemas], status_code=status.HTTP_200_OK)
async def get_livros(db: AsyncSession = Depends(get_session)):
    print('aqui')
    async with db as session:
        query = select(LivroModel)
        result = await session.execute(query)
        livros: List[LivroSchemas] = result.scalars().all()
        if livros:
            return livros
        else:
            raise HTTPException(detail="Nenhum livro localizado", status_code=status.HTTP_404_NOT_FOUND) 
    

@router.get('/{id}',response_model=LivroSchemasResponse)
async def get_livro(id:int, db : AsyncSession = Depends(get_session)):
    print('aqui 2 ')
    async with db as session:
        query = select(LivroModel).filter(LivroModel.id == id)
        result = await session.execute(query)
        livro: LivroSchemas = result.scalar_one_or_none()

        if livro :
            return livro
        else:
            raise HTTPException(detail="Livro não encontrado", status_code=status.HTTP_404_NOT_FOUND)


@router.put('/{id}', response_model=LivroSchemasResponse, status_code=status.HTTP_202_ACCEPTED)
async def put_livro(id:int, livro: LivroSchemas ,db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(LivroModel).filter(LivroModel.id == id)
        result = await session.execute(query)
        livro_antigo: LivroSchemas = result.scalar_one_or_none()

        if livro_antigo:
            livro_antigo.nome = livro.nome
            livro_antigo.preco = livro.preco
            await session.commit()

            return livro_antigo
        else:
            raise HTTPException(detail="Livro não encontrado", status_code=status.HTTP_404_NOT_FOUND)


@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_livro(id:int, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(LivroModel).filter(LivroModel.id == id)
        result = await session.execute(query)
        livro = result.scalar_one_or_none
        
        if livro:
            
            await session.delete(livro)
            await session.commit()

            return Response(status_code=status.HTTP_204_NO_CONTENT)
        else:
            raise HTTPException(detail="Livro não encontrado", status_code=status.HTTP_404_NOT_FOUND)