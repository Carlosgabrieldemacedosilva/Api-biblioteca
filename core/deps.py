
from typing import Generator
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import Session

#cria uma conexão com banco de dados e depois fecha
async def get_session() -> Generator:
    session: AsyncSession = Session()
    try: 
        yield session
    finally:
        await session.close()
