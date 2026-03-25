import os
from sqlalchemy import text, create_engine
from src.utils.db import DATABASE_URL
from dotenv import load_dotenv

load_dotenv(override=True)

autocommit_engine = create_engine(DATABASE_URL, execution_options={"isolation_level": "AUTOCOMMIT"})

with autocommit_engine.connect() as conn:
    print("Adding 'YARD' and 'METER' to unittype ENUM...")
    try:
        conn.execute(text("ALTER TYPE unittype ADD VALUE IF NOT EXISTS 'YARD'"))
    except Exception as e:
        print(f"Error adding YARD: {e}")
    try:
        conn.execute(text("ALTER TYPE unittype ADD VALUE IF NOT EXISTS 'METER'"))
    except Exception as e:
        print(f"Error adding METER: {e}")
        
    print("Updating rows to use uppercase ENUMs...")
    tables = ['products', 'sale_items', 'purchases', 'purchase_items']
    for table in tables:
        try:
            conn.execute(text(f"UPDATE {table} SET unit = 'YARD'::unittype WHERE unit::text ILIKE 'yard' OR unit::text ILIKE 'gaz'"))
            conn.execute(text(f"UPDATE {table} SET unit = 'METER'::unittype WHERE unit::text ILIKE 'meter'"))
        except Exception as e:
            print(f"Error updating {table}: {e}")
            
    # Print current enums
    enums = conn.execute(text("SELECT enumlabel FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE typname = 'unittype';")).fetchall()
    print('Current ENUMs:', [r[0] for r in enums])
    print("Fixed ENUM values successfully.")
