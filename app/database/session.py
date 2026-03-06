from sqlachemy.ext.asyncio import AsyncSession,create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel

from app.config import database_settings




engine = create_async_engine(
    # 
    database_settings.POSTGRES_URL,
    # echo=True  
    
)



async def create_db_tables():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)




async def get_session() -> AsyncSession:
    async_session = sessionmaker(
        bind=engine,
        expire_on_commit=False, 
        class_=AsyncSession
    )
    async with async_session() as session:
        yield session