import sys
from PySide6.QtWidgets import QApplication
from src.ui.main_window import MainWindow
from src.ui.login_window import LoginWindow
from src.utils.db import init_db
from src.controllers.auth_controller import AuthController
from seed_db import seed_data
from src.utils.security import validate_license
from src.ui.components import ActivationDialog

class POSApp:
    def __init__(self, app=None):
        self.app = app or QApplication.instance() or QApplication(sys.argv)
        init_db()
        
        # Create initial admin
        self.auth = AuthController()
        self.auth.create_initial_admin("admin", "admin123")
        
        seed_data()
        
        self.login_window = LoginWindow()
        self.main_window = None
        
        self.login_window.login_successful.connect(self.show_main)
        
    def run(self):
        self.login_window.show()
        return self.app.exec()
        
    def show_main(self, user):
        self.login_window.hide()
        if not self.main_window:
            self.main_window = MainWindow()
            self.main_window.logout_requested.connect(self.handle_logout)
        self.main_window.show()
        
    def handle_logout(self):
        self.main_window.hide()
        self.login_window.clear_inputs()
        self.login_window.show()

def main():
    # 0. Initialize QApplication first (needed for both License check/Dialog and Main App)
    app = QApplication.instance() or QApplication(sys.argv)
    
    # 1. License Check
    is_valid, msg, hwid = validate_license()
    
    # If not valid, show activation dialog
    if not is_valid:
        dialog = ActivationDialog(hwid, msg)
        if dialog.exec():
            # If activated successfully, proceed to POSApp
            # We need to re-validate just to be sure
            is_valid, msg, _ = validate_license()
            if not is_valid: sys.exit(0)
        else:
            # User closed dialog or failed activation
            sys.exit(0)

    # 2. Start Application
    app_instance = POSApp(app)
    sys.exit(app_instance.run())

if __name__ == "__main__":
    main()
