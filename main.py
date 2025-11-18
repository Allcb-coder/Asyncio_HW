import asyncio
from migration import create_database
from data_loader import main as load_data


async def run_all():
    """Run both migration and data loading"""
    print("=== Star Wars Data Migration ===")

    # Step 1: Create database and tables
    print("\n1. Creating database and tables...")
    create_database()

    # Step 2: Load data from API
    print("\n2. Loading data from Star Wars API...")
    await load_data()

    print("\n=== Migration completed successfully! ===")


if __name__ == "__main__":
    asyncio.run(run_all())