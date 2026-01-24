# from sqlmodel import SQLModel, Session, create_engine
# from models.events import Event

# database_file = "planner.db"
# database_connection_string = f"sqlite:///{database_file}"
# connect_args = {"check_same_thread": False}
# engine_url = create_engine(database_connection_string, echo=True, connect_args=connect_args)


# def conn():
#     SQLModel.metadata.create_all(engine_url)


# def get_session():
#     with Session(engine_url) as session:
#         yield session


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase


DATABASE_URL = "sqlite:///./planner.db"

engine = create_engine(DATABASE_URL, echo=True, connect_args={"check_same_thread": False})


SessionLocal = sessionmaker(autocommit=False, bind=engine)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
