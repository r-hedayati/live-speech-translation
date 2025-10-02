#!/usr/bin/env python
"""
Run script for the Live Speech Translation application.
This script handles environment setup and starts the application.
"""

import os
import sys
import subprocess
import argparse

def setup_env():
    """Set up the virtual environment if it doesn't exist."""
    if not os.path.exists('env'):
        print("Creating virtual environment...")
        subprocess.check_call([sys.executable, '-m', 'venv', 'env'])
        
    # Activate virtual environment
    if sys.platform == 'win32':
        activate_script = os.path.join('env', 'Scripts', 'activate')
    else:
        activate_script = os.path.join('env', 'bin', 'activate')
    
    if not os.environ.get('VIRTUAL_ENV'):
        print("Please activate the virtual environment:")
        print(f"source {activate_script}")
        sys.exit(1)

def install_requirements():
    """Install required packages."""
    if os.path.exists('requirements.txt'):
        print("Installing requirements...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])

def main():
    """Main function to parse arguments and run the app."""
    parser = argparse.ArgumentParser(description="Run the Live Speech Translation application")
    parser.add_argument('--port', type=int, default=5050,
                      help='Port to run the application on (default: 5050)')
    parser.add_argument('--debug', action='store_true',
                      help='Run in debug mode')
    parser.add_argument('--no-setup', action='store_true',
                      help='Skip environment setup')
    
    args = parser.parse_args()
    
    if not args.no_setup:
        setup_env()
        install_requirements()
    
    # Set environment variables
    os.environ['PORT'] = str(args.port)
    os.environ['DEBUG'] = str(args.debug).lower()
    
    # Run the application
    print(f"Starting application on port {args.port}, debug={args.debug}")
    subprocess.check_call([sys.executable, 'app.py'])

if __name__ == '__main__':
    main()