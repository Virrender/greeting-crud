
from sqlalchemy.orm import DeclarativeBase, Session
from sqlalchemy import create_engine


engine = create_engine("sqlite+pysqlite:///new.db")
class Base(DeclarativeBase):
    pass

# with orm now python works with Greeting class.. can be any name, no need of greeting actual table  like in sqlalchmey


