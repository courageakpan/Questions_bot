import os
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime

engine = create_engine('sqlite:///questions.db')
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Question(Base):
    __tablename__ = 'questions'
    
    id = Column(Integer, primary_key=True)
    text = Column(String, nullable=False)
    posted = Column(Boolean, nullable=False, default=False)
    posted_at = Column(DateTime, default=datetime.utcnow, nullable=True)

Base.metadata.create_all(engine)