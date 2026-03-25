from src.utils.db import SessionLocal
from src.models.models import Transaction
from datetime import datetime

db = SessionLocal()
today = datetime.utcnow().date()
print(f"Checking for cheques due today: {today}")

cheques = db.query(Transaction).filter(
    Transaction.payment_method == 'Cheque'
).all()

print(f"Total cheques found in DB: {len(cheques)}")
for c in cheques:
    withdraw_date = c.cheque_withdraw_date.date() if c.cheque_withdraw_date else None
    print(f"- ID: {c.id}, Amount: {c.amount}, Withdraw Date: {withdraw_date}")
    if withdraw_date == today:
        print("  FOUND DUE TODAY!")

db.close()
