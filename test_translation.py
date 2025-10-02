#!/usr/bin/env python
"""
Test script for translation services.
Run this to verify that translation and text-to-speech are working correctly.
"""

import sys
import os
import argparse
from pathlib import Path

# Load environment variables from .env file if it exists
env_file = Path('.env')
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key] = value

from translation_service import get_translation_service

def main():
    """Main function to test translation service."""
    parser = argparse.ArgumentParser(description="Test translation services")
    parser.add_argument('--source', type=str, default='fa',
                        help='Source language code (default: fa)')
    parser.add_argument('--target', type=str, default='en',
                        help='Target language code (default: en)')
    parser.add_argument('--text', type=str, 
                        default='سلام، این یک متن آزمایشی است.',
                        help='Text to translate')
    parser.add_argument('--service', type=str, default='dummy',
                        help='Translation service to use (default: dummy)')
    
    args = parser.parse_args()
    
    # Set the environment variable for the service type
    os.environ['TRANSLATION_SERVICE'] = args.service
    
    # Get the translation service
    translation_service = get_translation_service()
    
    # Print service info
    service_info = translation_service.get_info()
    print(f"Using translation service: {service_info['name']}")
    print(f"Supports TTS: {service_info['supports_tts']}")
    print(f"Supported languages: {len(service_info['supported_languages'])}")
    print()
    
    # Translate text
    print(f"Translating from {args.source} to {args.target}:")
    print(f"Original: {args.text}")
    
    try:
        translation = translation_service.translate_text(
            args.text, args.source, args.target
        )
        print(f"Translation: {translation}")
    except Exception as e:
        print(f"Translation error: {e}")
    
    # Test TTS if available
    if service_info['supports_tts']:
        print("\nTesting text-to-speech...")
        try:
            audio_data = translation_service.text_to_speech(translation, args.target)
            if audio_data:
                print(f"TTS successful, generated {len(audio_data)} bytes")
                
                # Save to a file if desired
                output_file = f"tts_output_{args.target}.wav"
                with open(output_file, 'wb') as f:
                    f.write(audio_data)
                print(f"Saved TTS output to {output_file}")
            else:
                print("TTS returned no data")
        except Exception as e:
            print(f"TTS error: {e}")

if __name__ == '__main__':
    main()