from src.utils.db import engine, SessionLocal
from sqlalchemy import text

def migrate():
    print("Starting migration: Adding initial_credit to vendors and customers...")
    
    with engine.connect() as conn:
        # Check if column exists for vendors
        try:
            conn.execute(text("ALTER TABLE vendors ADD COLUMN initial_credit FLOAT DEFAULT 0.0"))
            print("Added initial_credit to vendors table.")
        except Exception as e:
            if "already exists" in str(e).lower() or "duplicate column name" in str(e).lower():
                print("initial_credit already exists in vendors table.")
            else:
                print(f"Error adding initial_credit to vendors: {e}")

        # Check if column exists for customers
        try:
            conn.execute(text("ALTER TABLE customers ADD COLUMN initial_credit FLOAT DEFAULT 0.0"))
            print("Added initial_credit to customers table.")
        except Exception as e:
            if "already exists" in str(e).lower() or "duplicate column name" in str(e).lower():
                print("initial_credit already exists in customers table.")
            else:
                print(f"Error adding initial_credit to customers: {e}")
        
        conn.commit()

    print("Migration completed.")

if __name__ == "__main__":
    migrate()
