DATABASE_URL = "mysql+asyncmy://eventhub_user:password@localhost:3306/eventhub_db"

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(DATABASE_URL, echo=True, pool_size=10, max_overflow=20)


# Async session factory

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)



async def yield_db():
    async with AsyncSessionLocal() as session:
        yield session


