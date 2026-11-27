import os
import sys
import subprocess
import time

def install_package(package):
    print(f"Installing {package}...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def check_dependencies():
    required = ['streamlit', 'pandas', 'scikit-learn', 'joblib', 'matplotlib', 'seaborn', 'plotly']
    for package in required:
        try:
            __import__(package)
        except ImportError:
            print(f"{package} not found.")
            install_package(package)

def main():
    print("Checking environment...")
    try:
        check_dependencies()
        print("Environment OK.")
    except Exception as e:
        print(f"Environment warning: {e}")
        print("Attempting to run anyway...")

    print("Launching Dashboard...")
    # Run streamlit as a module
    cmd = [sys.executable, "-m", "streamlit", "run", "src/dashboard.py", "--server.port=8501", "--server.headless=true"]
    subprocess.run(cmd)

if __name__ == "__main__":
    main()
