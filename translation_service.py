"""
Translation services for the Live Speech Translation application.
This module provides interfaces to various translation services.
"""

import os
import logging
import base64
import json
import requests
from typing import Optional, Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import optional dependencies
try:
    from google.cloud import translate_v2 as translate
    GOOGLE_AVAILABLE = True
except ImportError:
    GOOGLE_AVAILABLE = False
    logger.warning("Google Cloud Translate not available. Install with: pip install google-cloud-translate")

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logger.warning("OpenAI not available. Install with: pip install openai")

try:
    import argostranslate.package
    import argostranslate.translate
    ARGOS_AVAILABLE = True
except ImportError:
    ARGOS_AVAILABLE = False
    logger.warning("ArgosTranslate not available. Install with: pip install argostranslate")

try:
    from gtts import gTTS
    import io
    GTTS_AVAILABLE = True
except ImportError:
    GTTS_AVAILABLE = False
    logger.warning("gTTS not available. Install with: pip install gtts")

class TranslationService:
    """Base class for translation services."""
    
    def __init__(self):
        self.name = "Base Translation Service"
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Translate text from source language to target language.
        
        Args:
            text: The text to translate
            source_lang: Source language code
            target_lang: Target language code
            
        Returns:
            Translated text
        """
        # Base implementation just returns the original text
        logger.warning(f"Using base translation service which does not perform translation")
        return f"[Translation not implemented] {text}"
    
    def text_to_speech(self, text: str, language: str) -> Optional[bytes]:
        """
        Convert text to speech audio.
        
        Args:
            text: The text to convert to speech
            language: The language code
            
        Returns:
            Audio data as bytes or None if not implemented
        """
        # Base implementation returns None
        logger.warning(f"Text-to-speech not implemented in base service")
        return None
    
    def get_info(self) -> Dict[str, Any]:
        """Get information about the translation service."""
        return {
            "name": self.name,
            "supports_tts": hasattr(self, "text_to_speech"),
            "supported_languages": self.get_supported_languages()
        }
    
    def get_supported_languages(self) -> Dict[str, str]:
        """Get mapping of supported language codes to names."""
        # Base implementation just returns common languages
        return {
            "en": "English",
            "fa": "Persian (Farsi)",
            "fr": "French",
            "es": "Spanish",
            "de": "German",
            "zh": "Chinese (Simplified)",
            "ja": "Japanese",
            "ko": "Korean",
            "ru": "Russian",
            "ar": "Arabic",
            "it": "Italian"
        }

class GoogleTranslateService(TranslationService):
    """Google Cloud Translate service."""
    
    def __init__(self, credentials_path: Optional[str] = None):
        super().__init__()
        self.name = "Google Cloud Translate"
        self.client = None
        
        if GOOGLE_AVAILABLE:
            try:
                if credentials_path:
                    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
                self.client = translate.Client()
            except Exception as e:
                logger.error(f"Failed to initialize Google Translate: {e}")
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text using Google Cloud Translate."""
        if not self.client:
            return f"[Google Translate unavailable] {text}"
        
        try:
            result = self.client.translate(
                text,
                source_language=source_lang,
                target_language=target_lang
            )
            return result['translatedText']
        except Exception as e:
            logger.error(f"Google Translate error: {e}")
            return f"[Translation error] {text}"
    
    def text_to_speech(self, text: str, language: str) -> Optional[bytes]:
        """Use Google Text-to-Speech if available, fallback to gTTS."""
        if GTTS_AVAILABLE:
            try:
                tts = gTTS(text=text, lang=language[:2])  # gTTS uses 2-letter codes
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)
                return fp.read()
            except Exception as e:
                logger.error(f"gTTS error: {e}")
        return None

class OpenAITranslationService(TranslationService):
    """OpenAI GPT-based translation service."""
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__()
        self.name = "OpenAI Translation"
        self.client = None
        
        if OPENAI_AVAILABLE:
            try:
                api_key = api_key or os.getenv('OPENAI_API_KEY')
                if api_key:
                    openai.api_key = api_key
                    self.client = openai
                else:
                    logger.warning("OpenAI API key not found")
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI: {e}")
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text using OpenAI GPT."""
        if not self.client:
            return f"[OpenAI unavailable] {text}"
        
        try:
            # Map language codes to names
            lang_names = {
                'en': 'English', 'fa': 'Persian', 'fr': 'French', 'es': 'Spanish',
                'de': 'German', 'zh': 'Chinese', 'ja': 'Japanese', 'ko': 'Korean',
                'ru': 'Russian', 'ar': 'Arabic', 'it': 'Italian'
            }
            
            source_name = lang_names.get(source_lang, source_lang)
            target_name = lang_names.get(target_lang, target_lang)
            
            prompt = f"Translate the following text from {source_name} to {target_name}. Only provide the translation, no explanations:\n\n{text}"
            
            response = self.client.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.1
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"OpenAI translation error: {e}")
            return f"[Translation error] {text}"

class ArgosTranslateService(TranslationService):
    """ArgosTranslate service for offline translation."""
    
    def __init__(self):
        super().__init__()
        self.name = "Argos Translate (Offline)"
        self.available_packages = set()
        
        if ARGOS_AVAILABLE:
            try:
                # Update package index
                argostranslate.package.update_package_index()
                available_packages = argostranslate.package.get_available_packages()
                for package in available_packages:
                    self.available_packages.add(f"{package.from_code}-{package.to_code}")
            except Exception as e:
                logger.error(f"Failed to initialize ArgosTranslate: {e}")
    
    def install_package(self, from_code: str, to_code: str) -> bool:
        """Install a language package for translation."""
        if not ARGOS_AVAILABLE:
            return False
        
        try:
            available_packages = argostranslate.package.get_available_packages()
            package_to_install = next(
                filter(
                    lambda x: x.from_code == from_code and x.to_code == to_code,
                    available_packages
                ),
                None
            )
            
            if package_to_install:
                argostranslate.package.install_from_path(package_to_install.download())
                self.available_packages.add(f"{from_code}-{to_code}")
                return True
        except Exception as e:
            logger.error(f"Failed to install Argos package {from_code}-{to_code}: {e}")
        
        return False
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text using ArgosTranslate."""
        if not ARGOS_AVAILABLE:
            return f"[ArgosTranslate unavailable] {text}"
        
        package_key = f"{source_lang}-{target_lang}"
        
        # Install package if not available
        if package_key not in self.available_packages:
            logger.info(f"Installing translation package: {package_key}")
            if not self.install_package(source_lang, target_lang):
                return f"[Package {package_key} unavailable] {text}"
        
        try:
            translated = argostranslate.translate.translate(text, source_lang, target_lang)
            return translated
        except Exception as e:
            logger.error(f"ArgosTranslate error: {e}")
            return f"[Translation error] {text}"

class LibreTranslateService(TranslationService):
    """LibreTranslate service (can be self-hosted or use public instance)."""
    
    def __init__(self, api_url: str = "https://libretranslate.de", api_key: Optional[str] = None):
        super().__init__()
        self.name = "LibreTranslate"
        self.api_url = api_url.rstrip('/')
        self.api_key = api_key
        self.supported_langs = None
        
        # Get supported languages
        self._get_supported_languages()
    
    def _get_supported_languages(self) -> Dict[str, str]:
        """Get supported languages from LibreTranslate API."""
        try:
            response = requests.get(f"{self.api_url}/languages")
            if response.status_code == 200:
                langs = response.json()
                self.supported_langs = {lang['code']: lang['name'] for lang in langs}
                return self.supported_langs
        except Exception as e:
            logger.error(f"Failed to get LibreTranslate languages: {e}")
        
        # Fallback to common languages
        return self.get_supported_languages()
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text using LibreTranslate."""
        try:
            data = {
                'q': text,
                'source': source_lang,
                'target': target_lang,
                'format': 'text'
            }
            
            if self.api_key:
                data['api_key'] = self.api_key
            
            response = requests.post(f"{self.api_url}/translate", data=data)
            
            if response.status_code == 200:
                result = response.json()
                return result['translatedText']
            else:
                logger.error(f"LibreTranslate API error: {response.status_code}")
                return f"[Translation error {response.status_code}] {text}"
        except Exception as e:
            logger.error(f"LibreTranslate error: {e}")
            return f"[Translation error] {text}"

class DummyTranslationService(TranslationService):
    """Dummy translation service for development and testing."""
    
    def __init__(self):
        super().__init__()
        self.name = "Dummy Translation Service"
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Mock translation by adding a prefix to the text."""
        return f"[{target_lang.upper()}] {text}"
    
    def text_to_speech(self, text: str, language: str) -> Optional[bytes]:
        """
        Mock TTS by returning a sample audio file.
        In a real implementation, this would call a TTS service.
        """
        logger.info(f"Dummy TTS called with text: {text[:30]}...")
        # Return empty bytes as this is just a dummy implementation
        return b''

# Factory function to get the appropriate translation service
def get_translation_service() -> TranslationService:
    """
    Get a translation service based on configuration.
    
    Environment variables:
    - TRANSLATION_SERVICE: Service type (google, openai, argos, libretranslate, dummy)
    - GOOGLE_APPLICATION_CREDENTIALS: Path to Google Cloud credentials file
    - OPENAI_API_KEY: OpenAI API key
    - LIBRETRANSLATE_URL: LibreTranslate API URL (default: https://libretranslate.de)
    - LIBRETRANSLATE_API_KEY: LibreTranslate API key (optional)
    
    Returns:
        A translation service instance
    """
    service_type = os.getenv("TRANSLATION_SERVICE", "dummy").lower()
    
    if service_type == "google":
        if GOOGLE_AVAILABLE:
            credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
            return GoogleTranslateService(credentials_path)
        else:
            logger.warning("Google Translate requested but not available, using dummy service")
            return DummyTranslationService()
    
    elif service_type == "openai":
        if OPENAI_AVAILABLE:
            api_key = os.getenv("OPENAI_API_KEY")
            return OpenAITranslationService(api_key)
        else:
            logger.warning("OpenAI requested but not available, using dummy service")
            return DummyTranslationService()
    
    elif service_type == "argos":
        if ARGOS_AVAILABLE:
            return ArgosTranslateService()
        else:
            logger.warning("ArgosTranslate requested but not available, using dummy service")
            return DummyTranslationService()
    
    elif service_type == "libretranslate":
        api_url = os.getenv("LIBRETRANSLATE_URL", "https://libretranslate.de")
        api_key = os.getenv("LIBRETRANSLATE_API_KEY")
        return LibreTranslateService(api_url, api_key)
    
    elif service_type == "dummy":
        return DummyTranslationService()
    
    else:
        logger.warning(f"Unknown translation service type: {service_type}, using dummy service")
        return DummyTranslationService()

# Default translation service instance
translation_service = get_translation_service()