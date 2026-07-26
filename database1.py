
from sqlalchemy import create_engine, Integer, Column, String
from sqlalchemy.orm import declarative_base, sessionmaker
DATABASE_URL="sqlite:///./love.db"
# create engine

engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
engine.connect()

# sessionmaker
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base=declarative_base()


#dependency
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
class Love(Base):
    __tablename__="LOVE"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    crushname=Column(String)
    percentage=Column(Integer)
Base.metadata.create_all(bind=engine)