import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import sys

# Load environment variables
if not load_dotenv():
    print("Warning: .env file not found")

PGHOST = os.getenv("PGHOST", "localhost")
PGPORT = os.getenv("PGPORT", "5432")
PGDATABASE = os.getenv("PGDATABASE", "14degree_pos")
PGUSER = os.getenv("PGUSER", "postgres")
PGPASSWORD = os.getenv("PGPASSWORD", "1234")

DATABASE_URL = f"postgresql://{PGUSER}:{PGPASSWORD}@{PGHOST}:{PGPORT}/{PGDATABASE}"
print(f"Connecting to {DATABASE_URL}...")

try:
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        print("Applying migration...")
        
        # Add columns to sale_items
        try:
            conn.execute(text("ALTER TABLE sale_items ADD COLUMN returned_quantity FLOAT DEFAULT 0.0;"))
            print("Successfully added returned_quantity to sale_items")
        except Exception as e:
            if "already exists" in str(e).lower():
                print("Column returned_quantity already exists in sale_items")
            else:
                print(f"Error adding to sale_items: {e}")

        # Add columns to transactions
        try:
            conn.execute(text("ALTER TABLE transactions ADD COLUMN product_return_id INTEGER;"))
            print("Successfully added product_return_id to transactions")
        except Exception as e:
            if "already exists" in str(e).lower():
                print("Column product_return_id already exists in transactions")
            else:
                print(f"Error adding to transactions: {e}")
        
        conn.commit()
        print("Migration completed successfully.")
except Exception as e:
    print(f"Connection error: {e}")
    sys.exit(1)
