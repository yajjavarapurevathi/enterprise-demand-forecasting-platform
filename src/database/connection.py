from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from src.config.settings import DB_CONFIG


def get_engine():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        host=DB_CONFIG["host"],
        port=int(DB_CONFIG["port"]),
        database=DB_CONFIG["database"],
    )

    return create_engine(url)