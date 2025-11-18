from sqlalchemy import create_engine
from models import Base


def create_database():
    # Create SQLite database
    engine = create_engine('sqlite:///starwars.db', echo=True)

    # Create all tables
    Base.metadata.create_all(engine)

    print("Database and tables created successfully!")


if __name__ == "__main__":
    create_database()