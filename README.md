# Star Wars Async Data Migration

## Project Overview
This project asynchronously loads character data from the Star Wars API (SWAPI) into a SQLite database using Python's asyncio and SQLAlchemy.

## Features
- Asynchronous API requests using aiohttp
- SQLite database with SQLAlchemy ORM
- Error handling for missing characters
- Concurrent data loading for performance
- Data validation and duplicate prevention

## Installation
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt


