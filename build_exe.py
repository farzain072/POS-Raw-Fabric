import os
import subprocess
import sys
import shutil

def build():
    print("🚀 Starting T1 Solutions POS Build Process...")
    
    # 1. Clean previous builds
    # 0. Environment check
    if not os.path.exists('.env'):
        print("⚠️  WARNING: .env file not found!")
        print("   The POS application requires database credentials in a .env file.")
        print("   Make sure to provide one in the final distribution folder.")

    # 1. Clean previous builds
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            try:
                print(f"🧹 Cleaning {folder}...")
                shutil.rmtree(folder)
            except PermissionError:
                print(f"❌ ERROR: Could not clean {folder} folder.")
                print("   The application or one of its files might still be open.")
                print("   Please close the POS application and any open build folders, then try again.")
                return
            
    # 2. Run PyInstaller
    print("📦 Bundling application (this may take a minute)...")
    try:
        # We use the updated pos_system.spec we just refined
        subprocess.check_call([
            sys.executable, "-m", "PyInstaller", 
            "--clean",
            "pos_system.spec"
        ])
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return

    # 3. Post-build setup
    dist_name = 'T1_POS'
    dist_path = os.path.join('dist', dist_name)
    data_path = os.path.join(dist_path, 'data')
    
    if not os.path.exists(data_path):
        os.makedirs(data_path)
        print("📁 Created internal data folder for logs/backups.")

    # Copy .env.example if it exists as a template
    if os.path.exists('.env'):
        shutil.copy('.env', os.path.join(dist_path, '.env.production_template'))
        print("📄 Copied .env as template (rename to .env in production).")

    print("\n" + "="*60)
    print("✨ BUILD COMPLETE!")
    print(f"📍 Executable Folder: {os.path.abspath(dist_path)}")
    print(f"🚀 Main Executable  : {os.path.join(dist_path, dist_name + '.exe')}")
    print("="*60)
    print("\nFinal Deployment Steps:")
    print(f"1. Navigate to {dist_path}")
    print("2. Ensure a valid '.env' file is present in that folder.")
    print("3. Run 'T1_POS.exe' to launch the application.")
    print("4. Distribution: Zip the entire 'T1_POS' folder for the client.")

if __name__ == "__main__":
    build()
