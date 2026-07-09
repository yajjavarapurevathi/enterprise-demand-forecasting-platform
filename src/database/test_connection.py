from sqlalchemy import text
from src.database.connection import get_engine


def main():
    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))

        print("\nConnected Successfully!\n")
        print(result.fetchone()[0])


if __name__ == "__main__":
    main()