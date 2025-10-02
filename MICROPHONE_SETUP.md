# Browser Microphone Access Setup

This guide helps you configure your browser to allow microphone access for the Live Speech Translation application.

## Chrome/Chromium Setup

### Method 1: Site Settings (Recommended)

1. Open Chrome and navigate to `chrome://settings/content/microphone`
2. Click "Add" next to "Allow"
3. Enter your localhost URL:
   - `http://localhost:5050` (default port)
   - `https://localhost:5050` (if using HTTPS)
4. Click "Add"

### Method 2: Address Bar Permission

1. Navigate to your application (e.g., `http://localhost:5050`)
2. Look for the microphone icon in the address bar
3. Click on it and select "Always allow"
4. Refresh the page

### Method 3: Chrome Flags (Development)

1. Navigate to `chrome://flags/`
2. Search for "Insecure origins treated as secure"
3. Add your localhost URL (e.g., `http://localhost:5050`)
4. Restart Chrome

### Method 4: Command Line (Development)

Start Chrome with these flags:

```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --use-fake-ui-for-media-stream --allow-running-insecure-content --unsafely-treat-insecure-origin-as-secure=http://localhost:5050

# Linux
google-chrome --use-fake-ui-for-media-stream --allow-running-insecure-content --unsafely-treat-insecure-origin-as-secure=http://localhost:5050

# Windows
chrome.exe --use-fake-ui-for-media-stream --allow-running-insecure-content --unsafely-treat-insecure-origin-as-secure=http://localhost:5050
```

## Firefox Setup

1. Navigate to your application
2. Click on the microphone icon in the address bar
3. Select "Allow" and check "Remember this decision"
4. Refresh the page

## Safari Setup

1. Go to Safari → Preferences → Websites → Microphone
2. Find your localhost entry or add it
3. Set permission to "Allow"

## Edge Setup

1. Navigate to `edge://settings/content/microphone`
2. Click "Add" next to "Allow"
3. Enter your localhost URL
4. Click "Add"

## Troubleshooting

### Common Issues

1. **Microphone not detected**: Check if your microphone is properly connected and working
2. **Permission denied**: Clear browser data and try again
3. **HTTPS required**: Some browsers require HTTPS for microphone access

### Testing Microphone Access

You can test if microphone access is working by:

1. Opening the browser's developer console (F12)
2. Running this JavaScript code:
   ```javascript
   navigator.mediaDevices.getUserMedia({ audio: true })
     .then(stream => console.log('Microphone access granted'))
     .catch(err => console.error('Microphone access denied:', err));
   ```

### Development Tips

- Use HTTPS in production (required by most browsers)
- Test with multiple browsers during development
- Consider providing clear instructions to users about enabling microphone access

## Production Deployment

For production deployment:

1. **Use HTTPS**: Most browsers require HTTPS for microphone access
2. **Valid SSL Certificate**: Self-signed certificates may not work
3. **User Instructions**: Provide clear guidance for users on enabling microphone access

---

**Note**: This is a prototype application developed by [Roommate Art Company](https://roommateart.com).
For support, contact [info@roommateart.com](mailto:info@roommateart.com).