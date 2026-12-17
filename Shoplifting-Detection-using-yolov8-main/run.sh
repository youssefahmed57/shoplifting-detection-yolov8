  #!/bin/bash

# Shoplifting Detection Project Runner
# This script installs dependencies and runs the project

echo "=========================================="
echo "Shoplifting Detection - YOLOv8"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed"
    exit 1
fi

echo "Python version: $(python3 --version)"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip3 install --upgrade pip
pip3 install ultralytics numpy imutils opencv-python

# Check if installation was successful
if [ $? -ne 0 ]; then
    echo "Warning: Some dependencies may not have installed correctly"
    echo "Trying to continue anyway..."
fi

echo ""
echo "Running shoplifting detection..."
echo "Press 'q' to quit the video window"
echo ""

# Run the detection script
python3 shoplifting_detection.py "$@"

