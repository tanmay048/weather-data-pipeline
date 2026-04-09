from src.database import setup_database
from src.scheduler import start

setup_database()
start()