import os
from sqlalchemy import text, create_engine
from src.utils.db import DATABASE_URL

def migrate_pg():
    print("Starting PostgreSQL migration: Gaz to Yard")
    
    # We create an engine specifically with execution_options(isolation_level="AUTOCOMMIT")
    # because PostgreSQL does not allow ALTER TYPE inside a transaction block.
    autocommit_engine = create_engine(DATABASE_URL, execution_options={"isolation_level": "AUTOCOMMIT"})
    
    with autocommit_engine.connect() as conn:
        try:
            # 1. Update unittype Enum in Postgres
            print("Checking if 'yard' is in unittype ENUM...")
            res = conn.execute(text("SELECT enumlabel FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE typname = 'unittype';")).fetchall()
            existing_enums = [row[0] for row in res]
            
            if 'yard' not in existing_enums:
                print("Adding 'yard' to unittype ENUM...")
                conn.execute(text("ALTER TYPE unittype ADD VALUE IF NOT EXISTS 'yard'"))
            else:
                print("'yard' already exists in unittype ENUM.")
                
        except Exception as e:
            print(f"Error updating ENUM: {e}")

        # 2. Update existing rows where unit was 'gaz' or 'GAZ'
        tables = ['products', 'sale_items', 'purchases', 'purchase_items']
        for table in tables:
            try:
                # Update 'gaz' to 'yard'. We cast unit to text for comparison.
                # Then we cast 'yard' back to unittype.
                res = conn.execute(text(f"UPDATE {table} SET unit = 'yard'::unittype WHERE unit::text ILIKE 'gaz'"))
                rows_affected = res.rowcount
                if rows_affected > 0:
                    print(f"Updated {rows_affected} rows in {table}.")
                else:
                    print(f"No rows needed updating in {table}.")
            except Exception as e:
                print(f"Error updating {table}: {e}")
                
    print("Migration completed successfully.")

if __name__ == "__main__":
    migrate_pg()
