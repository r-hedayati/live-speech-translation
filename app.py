"""
Live Speech Translation Application

This Flask application provides real-time speech-to-text, translation, and text-to-speech capabilities
for live performances, allowing actors' dialogue to be translated to English in real-time.
"""

from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room, leave_room
import os
import uuid
import time
import logging
import base64
from typing import Dict, List, Any
from pathlib import Path

# Load environment variables from .env file if it exists
env_file = Path('.env')
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key] = value

# Import translation service after loading environment variables
from translation_service import translation_service

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-dev-key-change-in-production')

# Configure SocketIO
socketio = SocketIO(
    app,
    cors_allowed_origins="*",
    logger=True,
    engineio_logger=True,
    async_mode='threading',
    ping_timeout=20,
    ping_interval=5,
)

# Global variables
ROOMS = {}  # Store room information: {room_id: {'speakers': [], 'listeners': [], 'source_lang': 'fr', etc.}}
ACTIVE_SESSIONS = {}  # Map user IDs to rooms they're in

# Routes
@app.route('/')
def index():
    """Render the landing page."""
    return render_template('index.html')

@app.route('/speaker')
def speaker():
    """Render the speaker page."""
    room_id = request.args.get('room', '')
    source_lang = request.args.get('source_lang', 'fr')  # Default to French
    return render_template('speaker.html', room_id=room_id, source_lang=source_lang)

@app.route('/listener')
def listener():
    """Render the listener page."""
    room_id = request.args.get('room', '')
    target_lang = request.args.get('target_lang', 'en')
    
    # If the room exists, use its target language
    if room_id in ROOMS:
        target_lang = ROOMS[room_id].get('target_lang', target_lang)
        
    return render_template('listener.html', room_id=room_id, target_lang=target_lang)

@app.route('/create_room', methods=['POST'])
def create_room():
    """Create a new translation room."""
    room_id = str(uuid.uuid4())[:8]  # Generate a short unique ID
    source_lang = request.json.get('source_lang', 'fr')
    target_lang = request.json.get('target_lang', 'en')
    
    ROOMS[room_id] = {
        'speakers': [],
        'listeners': [],
        'source_lang': source_lang,
        'target_lang': target_lang,
        'created_at': time.time()
    }
    
    logger.info(f"Created room {room_id} with source={source_lang}, target={target_lang}")
    return jsonify({
        'room_id': room_id, 
        'source_lang': source_lang,
        'target_lang': target_lang
    })

# Socket.IO event handlers
@socketio.on('connect')
def on_connect():
    """Handle client connection."""
    logger.info(f"Client connected: {request.sid}")
    emit('connection_response', {'status': 'connected', 'client_id': request.sid})

@socketio.on('disconnect')
def on_disconnect():
    """Handle client disconnection."""
    user_id = request.sid
    logger.info(f"Client disconnected: {user_id}")
    
    # Clean up user's room membership if any
    if user_id in ACTIVE_SESSIONS:
        room_id = ACTIVE_SESSIONS[user_id]['room']
        role = ACTIVE_SESSIONS[user_id]['role']
        
        if room_id in ROOMS:
            if role == 'speaker':
                ROOMS[room_id]['speakers'].remove(user_id)
            else:
                ROOMS[room_id]['listeners'].remove(user_id)
            
            # Notify room that user left
            emit('user_left', {
                'user_id': user_id,
                'role': role
            }, room=room_id)
            
            # Clean up empty rooms
            if not ROOMS[room_id]['speakers'] and not ROOMS[room_id]['listeners']:
                logger.info(f"Cleaning up empty room: {room_id}")
                del ROOMS[room_id]
        
        del ACTIVE_SESSIONS[user_id]

@socketio.on('join')
def on_join(data):
    """Handle a client joining a room."""
    user_id = request.sid
    room_id = data.get('room')
    role = data.get('role', 'listener')  # 'speaker' or 'listener'
    target_language = data.get('target_language')  # Optional, for listeners
    
    if not room_id or room_id not in ROOMS:
        emit('error', {'message': 'Invalid room ID'})
        return
    
    # Join the room
    join_room(room_id)
    
    # Record user's membership
    ACTIVE_SESSIONS[user_id] = {
        'room': room_id,
        'role': role,
        'joined_at': time.time()
    }
    
    # Add target language for listeners if specified
    if role == 'listener' and target_language:
        ACTIVE_SESSIONS[user_id]['target_language'] = target_language
    
    # Add to appropriate list
    if role == 'speaker':
        ROOMS[room_id]['speakers'].append(user_id)
    else:
        ROOMS[room_id]['listeners'].append(user_id)
    
    # Get room info
    room_info = {
        'room_id': room_id,
        'source_lang': ROOMS[room_id]['source_lang'],
        'target_lang': ROOMS[room_id]['target_lang'],
        'speakers_count': len(ROOMS[room_id]['speakers']),
        'listeners_count': len(ROOMS[room_id]['listeners'])
    }
    
    # Notify room that user joined
    emit('user_joined', {
        'user_id': user_id,
        'role': role,
        'room_info': room_info
    }, room=room_id)
    
    # Acknowledge join
    emit('join_response', {'status': 'success', 'room_info': room_info})
    
    logger.info(f"User {user_id} joined room {room_id} as {role}")

@socketio.on('leave')
def on_leave(data):
    """Handle a client leaving a room."""
    user_id = request.sid
    room_id = data.get('room')
    
    if not room_id or room_id not in ROOMS:
        emit('error', {'message': 'Invalid room ID'})
        return
    
    # Check if user is in this room
    if user_id in ACTIVE_SESSIONS and ACTIVE_SESSIONS[user_id]['room'] == room_id:
        role = ACTIVE_SESSIONS[user_id]['role']
        
        # Remove from appropriate list
        if role == 'speaker':
            ROOMS[room_id]['speakers'].remove(user_id)
        else:
            ROOMS[room_id]['listeners'].remove(user_id)
        
        # Leave the room
        leave_room(room_id)
        
        # Notify room that user left
        emit('user_left', {
            'user_id': user_id,
            'role': role
        }, room=room_id)
        
        # Clean up user's membership
        del ACTIVE_SESSIONS[user_id]
        
        # Clean up empty rooms
        if not ROOMS[room_id]['speakers'] and not ROOMS[room_id]['listeners']:
            logger.info(f"Cleaning up empty room: {room_id}")
            del ROOMS[room_id]
        
        logger.info(f"User {user_id} left room {room_id}")
        emit('leave_response', {'status': 'success'})
    else:
        emit('error', {'message': 'You are not in this room'})

@socketio.on('speech')
def on_speech(data):
    """Handle speech data from speaker."""
    user_id = request.sid
    room_id = data.get('room')
    transcript = data.get('transcript')
    final = data.get('final', False)
    language = data.get('language')
    
    if not room_id or room_id not in ROOMS:
        emit('error', {'message': 'Invalid room ID'})
        return
    
    # Check if user is a speaker in this room
    if (user_id in ACTIVE_SESSIONS and 
        ACTIVE_SESSIONS[user_id]['room'] == room_id and 
        ACTIVE_SESSIONS[user_id]['role'] == 'speaker'):
        
        # Generate a unique ID for this transcript
        transcript_id = str(uuid.uuid4())
        
        # Emit transcript to all room members
        emit('transcript', {
            'id': transcript_id,
            'speaker_id': user_id,
            'transcript': transcript,
            'final': final,
            'language': language,
            'timestamp': time.time()
        }, room=room_id)
        
        if final:
            logger.info(f"Final transcript from {user_id} in room {room_id}: {transcript}")
            
            # Get target language for this room (default to English)
            target_lang = ROOMS[room_id].get('target_lang', 'en')
            source_lang = ROOMS[room_id].get('source_lang', language)
            
            # Use translation service
            try:
                # Translate the text
                translation = translation_service.translate_text(
                    transcript, source_lang, target_lang
                )
                
                # Generate speech from the translation if supported
                audio_data = None
                try:
                    audio_bytes = translation_service.text_to_speech(translation, target_lang)
                    if audio_bytes:
                        audio_data = base64.b64encode(audio_bytes).decode('utf-8')
                except Exception as e:
                    logger.error(f"TTS error: {e}")
                
                # Emit translation to all room members
                emit('translation', {
                    'id': transcript_id,
                    'speaker_id': user_id,
                    'original': transcript,
                    'translation': translation,
                    'source_lang': source_lang,
                    'target_lang': target_lang,
                    'audio': audio_data,
                    'timestamp': time.time()
                }, room=room_id)
                
            except Exception as e:
                logger.error(f"Translation error: {e}")
                # Fall back to a simple message on error
                emit('translation', {
                    'id': transcript_id,
                    'speaker_id': user_id,
                    'original': transcript,
                    'translation': f"[Translation error: {str(e)}]",
                    'source_lang': source_lang,
                    'target_lang': target_lang,
                    'timestamp': time.time()
                }, room=room_id)
    else:
        emit('error', {'message': 'You are not authorized to speak in this room'})

@socketio.on('audio')
def on_audio(data):
    """Handle TTS audio data."""
    user_id = request.sid
    room_id = data.get('room')
    audio_data = data.get('audio')  # This would be base64-encoded audio data
    
    if not room_id or room_id not in ROOMS:
        emit('error', {'message': 'Invalid room ID'})
        return
    
    # Check if user is in this room
    if user_id in ACTIVE_SESSIONS and ACTIVE_SESSIONS[user_id]['room'] == room_id:
        # Broadcast audio to all listeners
        emit('audio', {
            'speaker_id': user_id,
            'audio': audio_data,
            'timestamp': time.time()
        }, room=room_id)
    else:
        emit('error', {'message': 'You are not in this room'})

# Start the application
if __name__ == '__main__':
    # Default port 5050 to avoid conflict with the other application
    port = int(os.getenv('PORT', 5050))
    debug = os.getenv('DEBUG', 'True').lower() in ('true', '1', 't')
    
    logger.info(f"Starting application on port {port}, debug={debug}")
    socketio.run(app, host='0.0.0.0', port=port, debug=debug)