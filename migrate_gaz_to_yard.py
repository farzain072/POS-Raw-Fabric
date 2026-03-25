import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'pos_database.db')

def migrate():
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    tables = ['products', 'sale_items', 'purchases', 'purchase_items']
    
    for table in tables:
        try:
            cursor.execute(f"UPDATE {table} SET unit = 'yard' WHERE unit = 'gaz'")
            rows_affected = cursor.rowcount
            if rows_affected > 0:
                print(f"Updated {rows_affected} rows in {table}.")
        except Exception as e:
            print(f"Error updating {table}: {e}")

    conn.commit()
    conn.close()
    print("Migration completed successfully.")

if __name__ == "__main__":
    migrate()
