from src.utils.db import engine
from sqlalchemy import text

def migrate():
    print("Starting migration: Add is_accounted to transactions...")
    with engine.connect() as conn:
        # 1. Add column if it doesn't exist
        try:
            conn.execute(text("ALTER TABLE transactions ADD COLUMN is_accounted BOOLEAN DEFAULT FALSE"))
            conn.commit()
            print("Column 'is_accounted' added successfully.")
        except Exception as e:
            print(f"Column might already exist or error: {e}")

        # 2. Back-populate data
        # Non-cheques should be accounted (already affected balance)
        conn.execute(text("""
            UPDATE transactions 
            SET is_accounted = TRUE 
            WHERE payment_method != 'Cheque' OR payment_method IS NULL
        """))
        
        # Cleared cheques should be accounted
        conn.execute(text("""
            UPDATE transactions 
            SET is_accounted = TRUE 
            WHERE payment_method = 'Cheque' AND payment_status = 'Cleared'
        """))
        
        # Others (Pending/Bounced) stay False
        conn.commit()
        print("Data back-populated successfully.")

if __name__ == "__main__":
    migrate()
