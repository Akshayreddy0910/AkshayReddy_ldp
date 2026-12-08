from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .constants import DATABASE_URL, SQLITE_CONNECT_ARGS

engine = create_engine(
    DATABASE_URL,
    connect_args=SQLITE_CONNECT_ARGS
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
