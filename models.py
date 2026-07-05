from sqlalchemy import  Integer, String, Column
from database import Base

class Greetings(Base):
    __tablename__='greetings'
    id= Column(Integer, primary_key=True)
    name=Column(String)
    welcome=Column(String)
    compliment=Column(String)
