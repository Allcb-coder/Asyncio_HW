import aiohttp
import asyncio
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Character
import time


class StarWarsDataLoader:
    def __init__(self):
        self.base_url = "https://www.swapi.tech/api/people/"
        self.engine = create_engine('sqlite:///starwars.db')
        self.Session = sessionmaker(bind=self.engine)

    async def fetch_character(self, session: aiohttp.ClientSession, character_id: int):
        """Fetch a single character from SWAPI"""
        url = f"{self.base_url}{character_id}"
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                if response.status == 200:
                    data = await response.json()
                    return data
                else:
                    print(f"Character {character_id} not found (Status: {response.status})")
                    return None
        except Exception as e:
            print(f"Error fetching character {character_id}: {e}")
            return None

    async def process_character(self, session: aiohttp.ClientSession, character_id: int):
        """Process and save a single character to database"""
        data = await self.fetch_character(session, character_id)

        if data and data.get('result'):
            character_data = data['result']['properties']

            # Create Character object
            character = Character(
                id=int(character_data.get('uid') or character_id),
                birth_year=character_data.get('birth_year', 'unknown'),
                eye_color=character_data.get('eye_color', 'unknown'),
                gender=character_data.get('gender', 'unknown'),
                hair_color=character_data.get('hair_color', 'unknown'),
                homeworld=character_data.get('homeworld', 'unknown'),
                mass=character_data.get('mass', 'unknown'),
                name=character_data.get('name', 'Unknown'),
                skin_color=character_data.get('skin_color', 'unknown')
            )

            # Save to database (synchronous operation)
            db_session = self.Session()
            try:
                # Check if character already exists
                existing = db_session.query(Character).filter_by(id=character.id).first()
                if not existing:
                    db_session.add(character)
                    db_session.commit()
                    print(f"✅ Saved character: {character.name} (ID: {character.id})")
                else:
                    print(f"⚠️ Character {character.name} (ID: {character.id}) already exists")
            except Exception as e:
                db_session.rollback()
                print(f"❌ Error saving character {character_id}: {e}")
            finally:
                db_session.close()

            return character
        return None

    async def load_all_characters(self, max_id=100):
        """Load all characters up to max_id"""
        start_time = time.time()

        # Use aiohttp session for connection pooling
        connector = aiohttp.TCPConnector(limit=10)  # Limit concurrent connections
        async with aiohttp.ClientSession(connector=connector) as session:
            # Create tasks for all character IDs
            tasks = []
            for character_id in range(1, max_id + 1):
                task = self.process_character(session, character_id)
                tasks.append(task)

            # Wait for all tasks to complete
            results = await asyncio.gather(*tasks, return_exceptions=True)

            # Count successful results
            successful = sum(1 for result in results if result is not None and not isinstance(result, Exception))

            end_time = time.time()
            print(f"\n🎉 Completed in {end_time - start_time:.2f} seconds")
            print(f"✅ Successfully loaded {successful} characters out of {max_id} attempts")

    async def get_character_count(self):
        """Get approximate character count from API"""
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(self.base_url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get('total', 100)
                    return 100
            except Exception as e:
                print(f"Error getting character count: {e}")
                return 100


async def main():
    loader = StarWarsDataLoader()

    # Get approximate character count
    print("🔍 Getting character count from API...")
    character_count = await loader.get_character_count()
    print(f"📊 Found approximately {character_count} characters in API")

    # Load all characters
    print("🚀 Starting data loading process...")
    await loader.load_all_characters(max_id=min(character_count, 100))  # Limit to 100 for testing


if __name__ == "__main__":
    asyncio.run(main())