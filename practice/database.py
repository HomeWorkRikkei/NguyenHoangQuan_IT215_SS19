from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy_utils import database_exists , create_database

DATBASE_URL = "mysql+pymysql://root:td_tomhung2007@localhost:3306/hospital_db"

engine = create_engine(DATBASE_URL, pool_size=10, max_overflow=20)
if not database_exists(engine.url):
    create_database(engine.url)



sessionLocal = sessionmaker(
    bind=engine,
    autoflush=False
)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
