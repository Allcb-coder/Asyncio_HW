from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Character


def verify_data():
    engine = create_engine('sqlite:///starwars.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    characters = session.query(Character).all()

    print(f"📊 Total characters in database: {len(characters)}")
    print("\n📋 First 10 characters:")
    for char in characters[:10]:
        print(f"  ID: {char.id:2d} | Name: {char.name:20} | Gender: {char.gender:8} | Mass: {char.mass}")

    session.close()


if __name__ == "__main__":
    verify_data()