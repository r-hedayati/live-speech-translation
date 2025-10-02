#!/usr/bin/env python
"""
Configuration script for Live Speech Translation services.
This script helps users set up different translation services.
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

def install_service_requirements(service: str):
    """Install requirements for a specific translation service."""
    requirements_map = {
        'google': 'requirements-google.txt',
        'openai': 'requirements-openai.txt',
        'argos': 'requirements-argos.txt'
    }
    
    if service not in requirements_map:
        print(f"Unknown service: {service}")
        return False
    
    requirements_file = requirements_map[service]
    
    if not os.path.exists(requirements_file):
        print(f"Requirements file not found: {requirements_file}")
        return False
    
    print(f"Installing requirements for {service} service...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', requirements_file])
        print(f"Successfully installed {service} service requirements")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install {service} requirements: {e}")
        return False

def setup_environment_variables(service: str):
    """Guide user through setting up environment variables."""
    env_file = Path('.env')
    
    print(f"\nSetting up environment variables for {service} service...")
    
    if service == 'google':
        print("\nFor Google Cloud Translate:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a new project or select an existing one")
        print("3. Enable the Cloud Translation API")
        print("4. Create a service account and download the JSON credentials file")
        
        credentials_path = input("Enter the path to your Google Cloud credentials JSON file: ").strip()
        if credentials_path and os.path.exists(credentials_path):
            with open(env_file, 'a') as f:
                f.write(f"TRANSLATION_SERVICE=google\n")
                f.write(f"GOOGLE_APPLICATION_CREDENTIALS={credentials_path}\n")
            print("Google Cloud Translate configured successfully!")
        else:
            print("Invalid credentials file path. Please try again.")
    
    elif service == 'openai':
        print("\nFor OpenAI Translation:")
        print("1. Go to https://platform.openai.com/")
        print("2. Create an account or sign in")
        print("3. Navigate to API keys section")
        print("4. Create a new API key")
        
        api_key = input("Enter your OpenAI API key: ").strip()
        if api_key:
            with open(env_file, 'a') as f:
                f.write(f"TRANSLATION_SERVICE=openai\n")
                f.write(f"OPENAI_API_KEY={api_key}\n")
            print("OpenAI translation configured successfully!")
        else:
            print("No API key provided. Please try again.")
    
    elif service == 'argos':
        print("\nFor ArgosTranslate (Offline):")
        print("ArgosTranslate works offline and downloads language models as needed.")
        print("No API keys are required.")
        
        with open(env_file, 'a') as f:
            f.write(f"TRANSLATION_SERVICE=argos\n")
        print("ArgosTranslate configured successfully!")
    
    elif service == 'libretranslate':
        print("\nFor LibreTranslate:")
        print("You can use the public instance or set up your own server.")
        
        use_public = input("Use public LibreTranslate instance? (y/n): ").strip().lower()
        
        if use_public == 'y':
            api_url = "https://libretranslate.de"
            api_key = input("Enter API key (optional, leave blank for free tier): ").strip()
        else:
            api_url = input("Enter your LibreTranslate server URL: ").strip()
            api_key = input("Enter API key (if required): ").strip()
        
        with open(env_file, 'a') as f:
            f.write(f"TRANSLATION_SERVICE=libretranslate\n")
            f.write(f"LIBRETRANSLATE_URL={api_url}\n")
            if api_key:
                f.write(f"LIBRETRANSLATE_API_KEY={api_key}\n")
        
        print("LibreTranslate configured successfully!")

def main():
    """Main configuration function."""
    parser = argparse.ArgumentParser(description="Configure translation services")
    parser.add_argument('--service', type=str, 
                       choices=['google', 'openai', 'argos', 'libretranslate', 'dummy'],
                       help='Translation service to configure')
    parser.add_argument('--list-services', action='store_true',
                       help='List available translation services')
    
    args = parser.parse_args()
    
    if args.list_services:
        print("Available translation services:")
        print("  dummy        - Dummy service for testing (no real translation)")
        print("  google       - Google Cloud Translate (requires API key)")
        print("  openai       - OpenAI GPT-based translation (requires API key)")
        print("  argos        - ArgosTranslate offline translation (no API key)")
        print("  libretranslate - LibreTranslate service (optional API key)")
        return
    
    if not args.service:
        print("Please specify a service to configure.")
        print("Use --list-services to see available options.")
        return
    
    if args.service == 'dummy':
        env_file = Path('.env')
        with open(env_file, 'a') as f:
            f.write(f"TRANSLATION_SERVICE=dummy\n")
        print("Dummy service configured (no real translation will occur)")
        return
    
    # Install requirements
    if not install_service_requirements(args.service):
        print("Failed to install service requirements. Exiting.")
        return
    
    # Set up environment variables
    setup_environment_variables(args.service)
    
    print(f"\n{args.service.title()} translation service is now configured!")
    print("You can now run the application with real translation capabilities.")

if __name__ == '__main__':
    main()