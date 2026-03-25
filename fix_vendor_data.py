from src.utils.db import SessionLocal
from src.models.models import Vendor, Purchase, Transaction, TransactionType
from sqlalchemy import func

def fix_vendor_data():
    db = SessionLocal()
    try:
        vendors = db.query(Vendor).all()
        for v in vendors:
            print(f"\nProcessing Vendor: {v.name}")
            # 1. Find purchases with paid_amount > 0 that lack a PAYMENT_MADE transaction
            purchases = db.query(Purchase).filter(Purchase.vendor_id == v.id, Purchase.paid_amount > 0).all()
            for p in purchases:
                has_tx = db.query(Transaction).filter(
                    Transaction.purchase_id == p.id,
                    Transaction.transaction_type == TransactionType.PAYMENT_MADE
                ).first()
                if not has_tx:
                    print(f"  - Adding missing payment tx for purchase {p.invoice_id}: Rs.{p.paid_amount}")
                    new_tx = Transaction(
                        transaction_type=TransactionType.PAYMENT_MADE,
                        vendor_id=v.id,
                        purchase_id=p.id,
                        amount=p.paid_amount,
                        description=f"Initial Payment for Invoice: {p.invoice_id or 'N/A'} (Restored)"
                    )
                    db.add(new_tx)

            db.flush()

            # 2. Recalculate balance: Total Purchases - Total Payments
            total_purchases = db.query(func.sum(Purchase.total_amount)).filter(Purchase.vendor_id == v.id).scalar() or 0.0
            total_payments = db.query(func.sum(Transaction.amount)).filter(
                Transaction.vendor_id == v.id,
                Transaction.transaction_type == TransactionType.PAYMENT_MADE
            ).scalar() or 0.0
            
            new_balance = total_purchases - total_payments
            if abs(v.current_balance - new_balance) > 0.01:
                print(f"  - Updating balance from {v.current_balance} to {new_balance}")
                v.current_balance = new_balance

        db.commit()
        print("\nVendor data correction completed successfully.")
    except Exception as e:
        db.rollback()
        print(f"Error during correction: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    fix_vendor_data()
