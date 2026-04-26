from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

SQLAlchemy_DB_URL = 'sqlite:///./blog.db'

engine = create_engine(SQLAlchemy_DB_URL, connect_args={'check_same_thread':False})

SessionLocal = sessionmaker(bind=engine, autoflush=False)

Base = declarative_base()