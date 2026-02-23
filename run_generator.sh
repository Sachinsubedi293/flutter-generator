#!/bin/bash
# Flutter Clean Architecture Generator Launcher
# Unix/Linux/Mac Shell Script

echo "================================================"
echo "Flutter Clean Architecture Generator"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed or not in PATH"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

echo "Starting generator..."
echo ""

# Change to generator directory
cd "$(dirname "$0")"

# Run the generator
python3 flutter_clean_arch_generator.py

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Failed to start generator"
    read -p "Press enter to continue..."
fi
