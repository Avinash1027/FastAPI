from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from src.config import Config
from src.books.models import Book, Base
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker
engine=create_async_engine(
    Config.DATABASE_URL
    # echo=True   -> generally used to print sql queries that are being performed by sqlalchemy, not used
)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_session() ->AsyncSession:
    Session=sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with Session() as session:
        yield session
    