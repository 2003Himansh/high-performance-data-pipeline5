from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./data.db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


class DataRecord(Base):

    __tablename__ = "data_records"

    id = Column(Integer, primary_key=True, index=True)
    value = Column(String)
    timestamp = Column(Float)


def create_tables():
    Base.metadata.create_all(bind=engine)