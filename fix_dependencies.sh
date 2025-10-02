#!/bin/bash
# Script to fix dependency issues by recreating the virtual environment

echo "Fixing dependency issues..."

# Directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is required but not found. Please install Python 3."
    exit 1
fi

# Remove old virtual environment
echo "Removing old virtual environment..."
rm -rf env

# Create new virtual environment
echo "Creating new virtual environment..."
python3 -m venv env

# Activate virtual environment
source env/bin/activate

# Install dependencies with specific versions
echo "Installing dependencies with compatible versions..."
pip install -r requirements.txt

echo ""
echo "Virtual environment has been recreated with compatible dependencies."
echo "You can now run the application using:"
echo "./start.sh"
echo ""