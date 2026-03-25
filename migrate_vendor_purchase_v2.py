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
    print("Starting Vendor Balance & Purchase Reporting migration...")
    with engine.connect() as conn:
        # 1. Update Vendors Table
        try:
            # Check if column 'balance' exists before renaming
            result = conn.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name='vendors' AND column_name='balance';"))
            if result.fetchone():
                conn.execute(text("ALTER TABLE vendors RENAME COLUMN balance TO current_balance;"))
                print("Renamed 'vendors.balance' to 'current_balance'.")
            else:
                print("'vendors.balance' already renamed or doesn't exist.")
        except Exception as e:
            print(f"Vendors table migration error: {e}")

        # 2. Update Purchases Table
        try:
            # Rename invoice_number to invoice_id
            result = conn.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name='purchases' AND column_name='invoice_number';"))
            if result.fetchone():
                conn.execute(text("ALTER TABLE purchases RENAME COLUMN invoice_number TO invoice_id;"))
                print("Renamed 'purchases.invoice_number' to 'invoice_id'.")

            # Add new columns to purchases
            cols_to_add = [
                ("product_sku", "VARCHAR"),
                ("product_name", "VARCHAR"),
                ("quantity", "DOUBLE PRECISION DEFAULT 0.0"),
                ("unit", "unittype"),
                ("purchase_cost", "DOUBLE PRECISION DEFAULT 0.0"),
                ("total_amount", "DOUBLE PRECISION DEFAULT 0.0"),
                ("paid_amount", "DOUBLE PRECISION DEFAULT 0.0"),
                ("remaining_amount", "DOUBLE PRECISION DEFAULT 0.0"),
                ("purchase_date", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
                ("timestamp", "TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
            ]
            
            for col_name, col_type in cols_to_add:
                result = conn.execute(text(f"SELECT column_name FROM information_schema.columns WHERE table_name='purchases' AND column_name='{col_name}';"))
                if not result.fetchone():
                    conn.execute(text(f"ALTER TABLE purchases ADD COLUMN {col_name} {col_type};"))
                    print(f"Added column 'purchases.{col_name}'.")

        except Exception as e:
            print(f"Purchases table migration error: {e}")

        conn.commit()
    print("Migration finished.")

if __name__ == "__main__":
    run_migration()
