import sys
import os

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.db import init_db
from src.models.models import Base

def run_init():
    print("Initializing Database...")
    try:
        init_db()
        print("Database initialized successfully!")
        
        # Verify tables created
        from src.utils.db import engine
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        print(f"Tables created: {', '.join(tables)}")
        
    except Exception as e:
        print(f"Error initializing database: {e}")

if __name__ == "__main__":
    run_init()
