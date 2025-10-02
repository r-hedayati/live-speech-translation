# 🎭 Live Speech Translation

> **⚠️ Prototype Version** - Developed by [Roommate Art Company](https://roommateart.com)

A real-time web application that enables live speech translation during performances, making multilingual content accessible to diverse audiences through automatic speech recognition, translation, and text-to-speech synthesis.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)

## ✨ Features

- 🎤 **Real-time Speech Recognition** in multiple languages
- 🌍 **Multi-language Translation** support 
- 🔊 **Text-to-Speech Synthesis** for natural audio output
- 👥 **Multi-user Sessions** with speaker and listener roles
- ⚡ **Low Latency** audio streaming
- 🎨 **Clean Web Interface** optimized for live performances
- 🔧 **Multiple Translation Services** (Google, OpenAI, LibreTranslate, Argos)

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/live-speech-translation.git
   cd live-speech-translation
   ```

2. **Set up the environment**
   ```bash
   python -m venv env
   source env/bin/activate  # Windows: env\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure the application**
   ```bash
   cp .env.example .env
   # Edit .env with your preferred settings
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://localhost:5050
   ```

## 📖 Documentation

- [🎤 Microphone Setup Guide](MICROPHONE_SETUP.md) - Browser configuration for microphone access
- [🤝 Contributing Guidelines](CONTRIBUTING.md) - How to contribute to this project
- [⚙️ Configuration Guide](.env.example) - Environment variables and settings

## 🎯 Use Cases

- **Live Theater Performances** - Real-time translation for international audiences
- **Conferences & Presentations** - Multilingual accessibility
- **Educational Content** - Language learning and accessibility
- **Cultural Events** - Breaking down language barriers

## 🛠️ Technology Stack

- **Backend**: Flask, Flask-SocketIO, Python 3.7+
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Real-time Communication**: Socket.IO
- **Speech Recognition**: Web Speech API
- **Translation Services**: Google Translate, OpenAI, LibreTranslate, Argos
- **Audio Processing**: Web Audio API

## 🌐 Translation Services

| Service | Type | Setup Complexity | Cost | Quality |
|---------|------|------------------|------|---------|
| Google Translate | Cloud | Medium | Paid | Excellent |
| OpenAI | Cloud | Easy | Paid | Very Good |
| LibreTranslate | Cloud/Self-hosted | Easy | Free/Paid | Good |
| Argos Translate | Offline | Medium | Free | Good |
| Dummy | Testing | None | Free | N/A |

## 📱 Browser Support

- ✅ Chrome 25+ (Recommended)
- ✅ Firefox 44+
- ✅ Safari 14.1+
- ✅ Edge 79+

**Note**: Microphone access requires user permission and HTTPS in production.

## 🔧 Development

### Prerequisites
- Python 3.7 or higher
- Modern web browser with microphone support
- Internet connection (for cloud translation services)

### Local Development
```bash
# Start development server
python app.py

# Run tests
python test_translation.py

# Fix dependencies
./fix_dependencies.sh
```

## 🚀 Deployment

For production deployment:

1. Use HTTPS (required for microphone access)
2. Configure a production-ready translation service
3. Set up proper environment variables
4. Consider using a production WSGI server like Gunicorn

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏢 About Roommate Art Company

This prototype is developed by [Roommate Art Company](https://roommateart.com), a creative technology company focused on innovative solutions for live performances and interactive experiences.

**Contact Us:**
- 📧 Email: [info@roommateart.com](mailto:info@roommateart.com)
- 🌐 Website: [roommateart.com](https://roommateart.com)

## 🤝 Contributing

We welcome contributions! Please read our [Contributing Guidelines](CONTRIBUTING.md) for details on how to submit pull requests, report issues, and contribute to this project.

## 📝 Changelog

- **v1.0.0** - Initial prototype release
  - Multi-language speech recognition
  - Real-time translation
  - Speaker/listener interfaces
  - Multiple translation service support

---

*Made with ❤️ by [Roommate Art Company](https://roommateart.com)*