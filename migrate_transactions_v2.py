from sqlalchemy import text
from src.utils.db import engine

def migrate_transactions():
    columns_to_add = [
        ("payment_method", "VARCHAR"),
        ("bank_name", "VARCHAR"),
        ("reference_number", "VARCHAR"),
        ("payee_name", "VARCHAR"),
        ("received_by", "VARCHAR"),
        ("payment_status", "VARCHAR")
    ]
    
    with engine.connect() as conn:
        print("Checking for missing columns in 'transactions' table...")
        for col_name, col_type in columns_to_add:
            try:
                # PostgreSQL check if column exists
                check_query = text(f"""
                    SELECT COUNT(*) 
                    FROM information_schema.columns 
                    WHERE table_name='transactions' AND column_name='{col_name}';
                """)
                result = conn.execute(check_query).scalar()
                
                if result == 0:
                    print(f"Adding column '{col_name}'...")
                    conn.execute(text(f"ALTER TABLE transactions ADD COLUMN {col_name} {col_type};"))
                    print(f"Column '{col_name}' added successfully.")
                else:
                    print(f"Column '{col_name}' already exists.")
            except Exception as e:
                print(f"Error adding column '{col_name}': {e}")
        
        conn.commit()
        print("Migration completed.")

if __name__ == "__main__":
    migrate_transactions()
