from src.utils.db import SessionLocal
from src.models.models import Vendor, Purchase, Transaction
db = SessionLocal()
vendor = db.query(Vendor).filter_by(name='Diamond Fabric').first()
if vendor:
    print(f'Vendor Balance: {vendor.current_balance}')
    purchases = db.query(Purchase).filter_by(vendor_id=vendor.id).all()
    print("Purchases:", [(p.total_amount, p.paid_amount, p.remaining_amount) for p in purchases])
    txs = db.query(Transaction).filter_by(vendor_id=vendor.id).all()
    print("Txs:", [(t.transaction_type.value, t.amount, t.description) for t in txs])
else:
    print("Vendor 'Diamond Fabric' not found.")
