import sys
import os

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.db import SessionLocal
from src.models.models import Category, Vendor, Product

def seed_data():
    db = SessionLocal()
    
    # Check and seed categories
    if not db.query(Category).first():
        print("Seeding Categories...")
        electronics = Category(name="Electronics", description="Gadgets and devices")
        groceries = Category(name="Groceries", description="Daily food items")
        db.add_all([electronics, groceries])
        db.commit()
    else:
        electronics = db.query(Category).filter_by(name="Electronics").first()
        groceries = db.query(Category).filter_by(name="Groceries").first()

    # Check and seed vendors
    if not db.query(Vendor).first():
        print("Seeding Vendors...")
        v1 = Vendor(name="Tech Supplies Inc.", contact_person="John Doe", phone="123-456", email="john@tech.com")
        v2 = Vendor(name="Global Foods", contact_person="Jane Smith", phone="987-654", email="jane@foods.com")
        db.add_all([v1, v2])
        db.commit()
    else:
        v1 = db.query(Vendor).filter_by(name="Tech Supplies Inc.").first()
        v2 = db.query(Vendor).filter_by(name="Global Foods").first()

    # Check and seed products
    if not db.query(Product).first() and electronics and groceries and v1 and v2:
        print("Seeding Products...")
        p1 = Product(barcode="1001", name="Wireless Mouse", category_id=electronics.id, 
                     vendor_id=v1.id, cost_price=15.0, sell_price=25.0, stock_quantity=50)
        p2 = Product(barcode="2001", name="Milk 1L", category_id=groceries.id, 
                     vendor_id=v2.id, cost_price=1.2, sell_price=2.0, stock_quantity=100)
        db.add_all([p1, p2])
        db.commit()

    db.close()
    print("Seeding completed successfully!")

if __name__ == "__main__":
    seed_data()
