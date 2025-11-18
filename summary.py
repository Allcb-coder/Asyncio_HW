from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from models import Character


def generate_summary():
    engine = create_engine('sqlite:///starwars.db')
    Session = sessionmaker(bind=engine)
    session = Session()

    # Total characters
    total_chars = session.query(Character).count()

    # Characters by gender
    gender_stats = session.query(
        Character.gender,
        func.count(Character.id)
    ).group_by(Character.gender).all()

    # Characters with mass data
    chars_with_mass = session.query(Character).filter(
        Character.mass != 'unknown'
    ).count()

    print("📊 STAR WARS CHARACTER DATABASE SUMMARY")
    print("=" * 50)
    print(f"Total characters in database: {total_chars}")
    print(f"Characters with known mass: {chars_with_mass}")
    print("\n📈 Gender Distribution:")
    for gender, count in gender_stats:
        print(f"  {gender or 'unknown'}: {count} characters")

    print(f"\n👑 First 5 characters:")
    first_five = session.query(Character).order_by(Character.id).limit(5).all()
    for char in first_five:
        print(f"  ID {char.id}: {char.name}")

    session.close()


if __name__ == "__main__":
    generate_summary()