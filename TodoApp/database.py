# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker
# from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# Postgresql connection
# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:test1234!@localhost/TodoApplicationDatabase"

# MySql
# SQLALCHEMY_DATABASE_URL ='mysql+pymysql://root:12345678@127.0.0.1:3306/TodoApplicationDatabase'

# sqlite
SQLALCHEMY_DATABASE_URL ='sqlite:///./todosapp.db'


engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


