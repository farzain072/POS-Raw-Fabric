import sqlite3
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.models import Base, Category, Vendor, Product, User, Sale, SaleItem
from src.utils.db import SessionLocal, engine, DATABASE_URL
from src.utils.paths import get_db_path

def migrate():
    # 1. Initialize Postgres Schema
    print("Initializing PostgreSQL schema...")
    Base.metadata.create_all(bind=engine)
    
    # 2. Connect to SQLite
    sqlite_path = get_db_path()
    if not os.path.exists(sqlite_path):
        print(f"Old SQLite database not found at {sqlite_path}")
        return
        
    print(f"Connecting to SQLite database: {sqlite_path}")
    sqlite_conn = sqlite3.connect(sqlite_path)
    sqlite_conn.row_factory = sqlite3.Row
    cursor = sqlite_conn.cursor()
    
    pg_db = SessionLocal()
    
    try:
        # Migrate Categories
        print("Migrating Categories...")
        cursor.execute("SELECT * FROM categories")
        for row in cursor.fetchall():
            if not pg_db.query(Category).filter_by(id=row['id']).first():
                pg_db.add(Category(id=row['id'], name=row['name'], description=row['description']))
        pg_db.commit()
        
        # Migrate Vendors
        print("Migrating Vendors...")
        cursor.execute("SELECT * FROM vendors")
        for row in cursor.fetchall():
            if not pg_db.query(Vendor).filter_by(id=row['id']).first():
                pg_db.add(Vendor(id=row['id'], name=row['name'], contact_person=row['contact_person'], 
                                 phone=row['phone'], email=row['email'], address=row['address']))
        pg_db.commit()
        
        # Migrate Products
        print("Migrating Products...")
        cursor.execute("SELECT * FROM products")
        for row in cursor.fetchall():
            if not pg_db.query(Product).filter_by(id=row['id']).first():
                pg_db.add(Product(id=row['id'], barcode=row['barcode'], sku=row['sku'], name=row['name'],
                                  description=row['description'], category_id=row['category_id'],
                                  vendor_id=row['vendor_id'], cost_price=row['cost_price'],
                                  sell_price=row['sell_price'], stock_quantity=row['stock_quantity'],
                                  min_stock_level=row['min_stock_level']))
        pg_db.commit()
        
        # Migrate Users
        print("Migrating Users...")
        cursor.execute("SELECT * FROM users")
        for row in cursor.fetchall():
            if not pg_db.query(User).filter_by(id=row['id']).first():
                pg_db.add(User(id=row['id'], username=row['username'], password_hash=row['password_hash'], role=row['role']))
        pg_db.commit()

        # Migrate Sales
        print("Migrating Sales...")
        cursor.execute("SELECT * FROM sales")
        for row in cursor.fetchall():
            if not pg_db.query(Sale).filter_by(id=row['id']).first():
                pg_db.add(Sale(id=row['id'], transaction_number=row['transaction_number'], 
                               total_amount=row['total_amount'], discount_amount=row['discount_amount'],
                               tax_amount=row['tax_amount'], payable_amount=row['payable_amount'],
                               payment_method=row['payment_method'], timestamp=row['timestamp'],
                               user_id=row['user_id'], customer_id=row['customer_id']))
        pg_db.commit()

        # Migrate Sale Items
        print("Migrating Sale Items...")
        cursor.execute("SELECT * FROM sale_items")
        for row in cursor.fetchall():
            if not pg_db.query(SaleItem).filter_by(id=row['id']).first():
                pg_db.add(SaleItem(id=row['id'], sale_id=row['sale_id'], product_id=row['product_id'],
                                   quantity=row['quantity'], unit_price=row['unit_price'],
                                   total_price=row['total_price']))
        pg_db.commit()

        print("Migration completed successfully!")
        
    except Exception as e:
        print(f"Error during migration: {e}")
        pg_db.rollback()
    finally:
        sqlite_conn.close()
        pg_db.close()

if __name__ == "__main__":
    confirm = input("This will attempt to migrate data from SQLite to PostgreSQL. Ensure .env is configured. Proceed? (y/n): ")
    if confirm.lower() == 'y':
        migrate()
