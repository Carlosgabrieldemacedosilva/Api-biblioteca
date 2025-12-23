from core.configs import settings
from core.database import engine


async def create_tables() -> None:
    import models._all_models
    print("CRIANDO TABELAS DO BANCO DE DADOS")

    async with engine.begin() as conn:
        await conn.run_sync(settings.DBModel.metadata.drop_all)
        await conn.run_sync(settings.DBModel.metadata.create_all)
    print("TABELAS CRIADAS")

if __name__=="__main__":
    import asyncio
    asyncio.run(create_tables())