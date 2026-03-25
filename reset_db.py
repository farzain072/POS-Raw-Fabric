import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from dotenv import load_dotenv

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.utils.db import engine, init_db
from src.models.models import Base
from seed_db import seed_data
from src.controllers.auth_controller import AuthController

def reset_database():
    print("WARNING: This will delete ALL data in the database!")
    print(f"Connecting to: {engine.url}")
    
    try:
        # Drop all tables
        print("Dropping all tables...")
        # For Postgres, we might need CASCADE if there are complex dependencies
        # Base.metadata.drop_all(bind=engine) 
        # But safer for Postgres to use a raw cascade drop if needed
        with engine.connect() as conn:
            # Get all table names
            from sqlalchemy import inspect
            inspector = inspect(engine)
            tables = inspector.get_table_names()
            for table in tables:
                print(f"Dropping table {table} CASCADE...")
                conn.execute(text(f'DROP TABLE IF EXISTS "{table}" CASCADE;'))
            conn.commit()
            
        print("Recreating tables...")
        init_db()
        
        print("Seeding initial data...")
        # Create initial admin
        auth = AuthController()
        auth.create_initial_admin("admin", "admin123")
        
        # Seed categories/products if desired
        seed_data()
        
        print("\nDatabase reset successfully! You have a fresh start.")
        print("Admin Login: admin / admin123")

    except Exception as e:
        print(f"Error during reset: {e}")

if __name__ == "__main__":
    reset_database()
