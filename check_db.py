import sys, os
sys.path.append('d:/pos2/pos_system')
from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'), override=True)
from src.utils.db import engine
from sqlalchemy import text

print(f"Connecting to {engine.url}")
with engine.connect() as conn:
    enums = conn.execute(text("SELECT enumlabel FROM pg_enum JOIN pg_type ON pg_enum.enumtypid = pg_type.oid WHERE typname = 'unittype';")).fetchall()
    print('ENUMS:', enums)
    try:
        res = conn.execute(text("SELECT DISTINCT unit FROM products")).fetchall()
        print('PRODUCTS:', res)
    except Exception as e:
        print('PRODUCTS ERROR:', e)
    try:
        res = conn.execute(text("SELECT DISTINCT unit FROM sale_items")).fetchall()
        print('SALE_ITEMS:', res)
    except Exception as e:
        print('SALE_ITEMS ERROR:', e)
