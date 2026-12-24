from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URI = 'sqlite:///./sqlite.db'

engine = create_engine(SQLALCHEMY_DATABASE_URI, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommite=False, autoflush=False, bind=engine)
Base = declarative_base()

class Cost(Base):
    __tablename__ = "cost"
    id = Column(Integer, primary_key=True,autoincrement=True)
    description=Column(String())
    amount=Column(Float)



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
