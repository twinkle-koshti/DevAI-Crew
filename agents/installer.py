# Executes pip install commands safely
import subprocess
import sys

def auto_install_packages(package_list_str: str):
    """Parses a comma-separated package string from AI and installs missing dependencies dynamically."""
    if not package_list_str or package_list_str.lower().strip() == "none":
        print("📦 No external dependencies required for this script.")
        return

    # Clean and split the package names
    packages = [pkg.strip() for pkg in package_list_str.split(",") if pkg.strip()]
    
    for package in packages:
        if package:
            print(f"📥 Automatically installing missing dependency: {package}...")
            try:
                # Runs 'pip install package_name' silently in background
                subprocess.run(
                    [sys.executable, "-m", "pip", "install", package], 
                    stdout=subprocess.DEVNULL, 
                    stderr=subprocess.PIPE,
                    check=True
                )
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install {package}. Error: {e.stderr.decode().strip()}")
