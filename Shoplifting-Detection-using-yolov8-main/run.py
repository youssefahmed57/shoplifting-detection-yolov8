#!/usr/bin/env python3
"""
Shoplifting Detection Project Runner
This script checks dependencies and runs the project
"""                 

import subprocess
import sys
import os

def check_and_install_dependencies():
    """Check if dependencies are installed, install if missing"""
    required_packages = {
        'ultralytics': 'ultralytics',
        'numpy': 'numpy',
        'imutils': 'imutils',
        'cv2': 'opencv-python'
    }
    
    missing_packages = []
    
    for module_name, package_name in required_packages.items():
        try:
            __import__(module_name)
            print(f"✓ {package_name} is installed")
        except ImportError:
            print(f"✗ {package_name} is missing")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\nInstalling missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install"] + missing_packages)
            print("✓ Dependencies installed successfully!")
        except subprocess.CalledProcessError:
            print("✗ Failed to install dependencies")
            print("Please install manually: pip3 install ultralytics numpy imutils opencv-python")
            return False
    
    return True

def main():
    print("=" * 50)
    print("Shoplifting Detection - YOLOv8")
    print("=" * 50)
    print()
    
    # Check and install dependencies
    if not check_and_install_dependencies():
        sys.exit(1)
    
    print()
    print("Running shoplifting detection...")
    print("Press 'q' to quit the video window")
    print()
    
    # Import and run the main script
    try:
        from shoplifting_detection import main as run_detection
        run_detection()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\nError running detection: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

