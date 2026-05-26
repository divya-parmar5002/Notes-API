from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URl="sqlite:///./notes.db"
engine=create_engine(
    DATABASE_URl,connect_args={"check_same_thread":False}

)
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base=declarative_base()