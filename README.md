# T1 Solutions POS - Modern Desktop Suite

A professional, offline-capable Point of Sale (POS) system built with **Python (PySide6)** and **SQLite**. This suite provides a robust set of tools for retail management, including real-time sales tracking, inventory control, and detailed reporting.

## 🚀 Features

### 🔐 Security & Access
- **Professional Login**: Secure authentication system with encrypted passwords using PBKDF2 hashing.
- **Logout System**: Seamlessly switch between users or lock the terminal.
- **Admin Setup**: Automatic creation of an initial admin account on first launch.

### 💳 POS Terminal
- **Live Search**: Instant product suggestions as you type (barcode or name).
- **Interactive Cart**: Editable quantities with real-time bill calculations using QSpinBoxes.
- **Advanced Display**: Product list view showing real-time stock levels with color-coded alerts.
- **Professional Receipts**: Dynamic HTML receipt generation with full print preview and printing support.

### 📊 Business Intelligence
- **Interactive Dashboard**: Real-time metric cards for Sales, Transactions, and Low Stock levels.
- **Leaderboard**: Displays top-selling products to help track performance.
- **Automatic Sync**: All pages (Dashboard, Inventory, Reports) update immediately after a sale.

### 📦 Inventory & Logistics
- **Full CRUD Support**: Add, edit, and delete products with ease.
- **Category Management**: Dedicated dialog for managing product groups.
- **Vendor CRM**: Link products to suppliers for better procurement tracking.
- **Low Stock Alerts**: Automated visual indicators for items that need restocking.

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Windows OS (recommended for native styles)

### Steps
1. **Clone the repository** (or navigate to the `pos_system` folder).
2. **Create a virtual environment**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```powershell
   pip install pyside6 sqlalchemy qtawesome cryptography
   ```
4. **Run the application**:
   ```powershell
   python main.py
   ```

## 🔑 Default Credentials
Use these credentials to log in for the first time:
- **Username**: `admin`
- **Password**: `admin123`

## 📂 Project Structure
- `src/ui/`: Contains all PySide6 window and page implementations.
- `src/controllers/`: Business logic and database interaction handlers.
- `src/models/`: SQLAlchemy database models.
- `src/utils/`: Database initialization and receipt utilities.
- `main.py`: Application entry point.

## 🛠️ Technologies Used
- **Frontend**: PySide6 (Qt for Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Cryptography**: PBKDF2 for password security
- **Icons**: FontAwesome (via QtAwesome)

---
Developed with ❤️ by T1 Solutions
