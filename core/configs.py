from typing import List,ClassVar

from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl

from sqlalchemy.ext.declarative import declarative_base



class Settings(BaseSettings):
    """
    Configurações da API
    """

    API_VERSION_STR: str = '/api/v1'
    DB_URL: str = 'sqlite+aiosqlite:///banco.db'

    DBModel: ClassVar = declarative_base()

    class Config():
        case_sensitive = True #manter tudo em maiusculo ou minusculo



settings = Settings()