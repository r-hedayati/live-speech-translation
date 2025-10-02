# Live Speech Translation

> **⚠️ Prototype Version** - This is a prototype application developed by [Roommate Art Company](https://roommateart.com)

A real-time web application for translating live speech during performances. This application allows speakers to have their speech automatically translated to English (or other languages) for audience members in real-time, making live performances accessible to multilingual audiences.

## Features

- Real-time speech recognition in multiple languages
- Translation to English (or other target languages)
- Text-to-speech synthesis for natural audio output
- Speaker and listener interfaces
- Multiple concurrent sessions support
- Low latency audio streaming

## Requirements

- Python 3.7+
- Flask and Flask-SocketIO
- Web browser with WebSpeech API support (Chrome, Edge, Firefox, etc.)
- Internet connection for cloud-based translation services

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/live-speech-translation.git
   cd live-speech-translation
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open a browser and navigate to:

   ```text
   http://localhost:5050
   ```

## Configuration

### Setting Up Translation Services

The application supports multiple translation services. Use the configuration script to set up your preferred service:

```bash
# List available services
python configure_translation.py --list-services

# Configure Google Cloud Translate
python configure_translation.py --service google

# Configure OpenAI translation
python configure_translation.py --service openai

# Configure offline ArgosTranslate
python configure_translation.py --service argos

# Configure LibreTranslate
python configure_translation.py --service libretranslate

# Use dummy service (for testing)
python configure_translation.py --service dummy
```

### Translation Service Options

1. **Google Cloud Translate** - High-quality commercial translation
   - Requires Google Cloud account and API key
   - Supports 100+ languages
   - Includes text-to-speech with gTTS

2. **OpenAI GPT** - AI-powered translation with context awareness
   - Requires OpenAI API key
   - Excellent for conversational text
   - More expensive but higher quality

3. **ArgosTranslate** - Free offline translation
   - No API keys required
   - Works completely offline
   - Downloads language models as needed
   - Good for privacy-sensitive applications

4. **LibreTranslate** - Open-source translation service
   - Can use public instance or self-host
   - Optional API key for higher limits
   - Good balance of quality and cost

5. **Dummy Service** - For testing and development
   - No real translation (just adds prefixes)
   - No external dependencies

## Usage

### Creating a Translation Session

1. On the homepage, select the source language (the language that will be spoken)
2. Click "Create Session"
3. Share the session ID with speakers and listeners

### For Speakers

1. Join the session as a speaker
2. Click "Start Speaking" to begin speech recognition
3. Speak naturally in the selected language
4. The application will automatically translate your speech and send it to listeners

### For Listeners

1. Join the session as a listener
2. Click "Enable Audio" to start receiving audio translations
3. Adjust volume as needed

## Technologies Used

- Flask and Flask-SocketIO for the backend server
- Web Speech API for speech recognition
- Translation services (configurable)
- Web Audio API for audio processing and playback
- Socket.IO for real-time communication

## Configuration

The application uses environment variables for configuration. See `.env.example` for all available options:

```bash
cp .env.example .env
# Edit .env with your configuration
```

## Contributing

This is a prototype project. For contributing guidelines or feature requests, please contact us at [info@roommateart.com](mailto:info@roommateart.com).

## Support

For technical support or questions about this prototype:

- Email: [info@roommateart.com](mailto:info@roommateart.com)
- Website: [roommateart.com](https://roommateart.com)

## License

MIT License - See LICENSE file for details.

## About Roommate Art Company

This project is developed by [Roommate Art Company](https://roommateart.com), a creative technology company focused on innovative solutions for live performances and interactive experiences.

## Acknowledgements

- Thanks to all contributors
- Inspired by the need for accessible live performances
- Built with modern web technologies for real-time communication
