from sqlalchemy import text
from src.utils.db import engine

def migrate():
    with engine.connect() as conn:
        print("Checking for missing column: cheque_withdraw_date...")
        
        # Check if the column already exists
        check_query = text("""
            SELECT count(*) 
            FROM information_schema.columns 
            WHERE table_name='transactions' AND column_name='cheque_withdraw_date';
        """)
        
        result = conn.execute(check_query).scalar()
        
        if result == 0:
            print("Adding column 'cheque_withdraw_date' to 'transactions' table...")
            conn.execute(text("ALTER TABLE transactions ADD COLUMN cheque_withdraw_date TIMESTAMP;"))
            conn.commit()
            print("Column added successfully.")
        else:
            print("Column 'cheque_withdraw_date' already exists.")

    print("Migration completed!")

if __name__ == "__main__":
    migrate()
