import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, Column, Integer, String, Float, DateTime, func
from sqlalchemy.orm import declarative_base, sessionmaker
load_dotenv()
engine = create_engine(URL.create('mysql+pymysql', username=os.getenv('DB_USER','root'), password=os.getenv('DB_PASSWORD',''), host=os.getenv('DB_HOST','localhost'), port=int(os.getenv('DB_PORT','3306')), database=os.getenv('DB_NAME','weather_db')), pool_pre_ping=True)
Session = sessionmaker(bind=engine)
Base = declarative_base()
class History(Base):
    __tablename__ = 'weather_history'
    id = Column(Integer, primary_key=True)
    city = Column(String(100), nullable=False)
    temperature = Column(Float)
    humidity = Column(Integer)
    wind_speed = Column(Float)
    description = Column(String(100))
    searched_at = Column(DateTime, server_default=func.now())
class Favourite(Base):
    __tablename__ = 'favourite_cities'
    id = Column(Integer, primary_key=True)
    city = Column(String(100), unique=True, nullable=False)
def get_db():
    with Session() as db:
        yield db
