import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

def run_migration():
    load_dotenv()
    db_url = f"postgresql://{os.getenv('PGUSER')}:{os.getenv('PGPASSWORD')}@{os.getenv('PGHOST')}:{os.getenv('PGPORT')}/{os.getenv('PGDATABASE')}"
    engine = create_engine(db_url)

    with engine.begin() as conn:
        try:
            conn.execute(text("ALTER TABLE products ADD COLUMN is_active BOOLEAN DEFAULT TRUE;"))
            print("Successfully added 'is_active' column to 'products' table.")
            
            # Ensure existing rows are set to True just in case
            conn.execute(text("UPDATE products SET is_active = TRUE WHERE is_active IS NULL;"))
            print("Set existing products to active.")
        except Exception as e:
            print(f"Migration error (already exists or other issue): {str(e)}")

if __name__ == "__main__":
    run_migration()
