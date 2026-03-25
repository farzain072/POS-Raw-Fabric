from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

PGHOST = os.getenv("PGHOST", "localhost")
PGPORT = os.getenv("PGPORT", "5432")
PGDATABASE = os.getenv("PGDATABASE", "14degree_pos")
PGUSER = os.getenv("PGUSER", "postgres")
PGPASSWORD = os.getenv("PGPASSWORD")

DATABASE_URL = f"postgresql://{PGUSER}:{PGPASSWORD}@{PGHOST}:{PGPORT}/{PGDATABASE}"
engine = create_engine(DATABASE_URL)

def run_migration():
    print("Starting Fabric specific migration...")
    with engine.connect() as conn:
        # 1. Create UnitType Enum in DB
        try:
            conn.execute(text("CREATE TYPE unittype AS ENUM ('METER', 'YARD');"))
            print("Created 'unittype' ENUM.")
        except Exception as e:
            print(f"ENUM creation skip/error: {e}")

        # 2. Alter Product table
        try:
            conn.execute(text("ALTER TABLE products ALTER COLUMN stock_quantity TYPE DOUBLE PRECISION USING stock_quantity::DOUBLE PRECISION;"))
            conn.execute(text("ALTER TABLE products ALTER COLUMN min_stock_level TYPE DOUBLE PRECISION USING min_stock_level::DOUBLE PRECISION;"))
            conn.execute(text("ALTER TABLE products ADD COLUMN unit unittype DEFAULT 'METER';"))
            print("Updated products table (Float quantities + Unit column).")
        except Exception as e:
            print(f"Products table error: {e}")

        # 3. Alter SaleItem table
        try:
            conn.execute(text("ALTER TABLE sale_items ALTER COLUMN quantity TYPE DOUBLE PRECISION USING quantity::DOUBLE PRECISION;"))
            conn.execute(text("ALTER TABLE sale_items ADD COLUMN unit unittype;"))
            print("Updated sale_items table (Float quantity + Unit column).")
        except Exception as e:
            print(f"Sale items table error: {e}")

        # 4. Alter PurchaseItem table
        try:
            conn.execute(text("ALTER TABLE purchase_items ALTER COLUMN quantity TYPE DOUBLE PRECISION USING quantity::DOUBLE PRECISION;"))
            conn.execute(text("ALTER TABLE purchase_items ADD COLUMN unit unittype;"))
            print("Updated purchase_items table (Float quantity + Unit column).")
        except Exception as e:
            print(f"Purchase items table error: {e}")

        conn.commit()
    print("Migration finished.")

if __name__ == "__main__":
    run_migration()
