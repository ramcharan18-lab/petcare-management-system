
from sqlalchemy import create_engine,URL
from sqlalchemy.orm import declarative_base,sessionmaker


DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Ramcharan@18",
    host="localhost",
    port=3306,
    database="petcare_mangement_db"
)


engine = create_engine(url=DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()



