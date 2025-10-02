# Contributing to Live Speech Translation

Thank you for your interest in contributing to this prototype project!

## About This Project

This is a prototype application developed by [Roommate Art Company](https://roommateart.com). We welcome feedback, bug reports, and suggestions for improvement.

## How to Contribute

### Reporting Issues

If you encounter any bugs or have suggestions for improvements:

1. Check if the issue already exists in the Issues section
2. If not, create a new issue with:
   - Clear description of the problem or suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your system information (OS, browser, etc.)

### Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/live-speech-translation.git
   cd live-speech-translation
   ```
3. Set up the development environment:
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   pip install -r requirements.txt
   ```
4. Copy the environment configuration:
   ```bash
   cp .env.example .env
   ```
5. Make your changes
6. Test your changes thoroughly
7. Create a pull request

### Pull Request Process

1. Ensure your code follows the existing style
2. Update documentation if needed
3. Test your changes with different translation services
4. Create a clear pull request description

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions focused and small

## Testing

Before submitting changes:

1. Test with the dummy translation service
2. If possible, test with at least one real translation service
3. Test in multiple browsers (Chrome, Firefox, Safari)
4. Verify both speaker and listener interfaces work

## Contact

For questions about contributing or this project:

- Email: [info@roommateart.com](mailto:info@roommateart.com)
- Website: [roommateart.com](https://roommateart.com)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.