"""
Flask web frontend for Emotion-Based Music Player
"""

from flask import Flask, render_template, jsonify, Response
from flask_socketio import SocketIO, emit
import base64
import json
import sys
import os

# Try to import cv2, but allow server to run without it
try:
    import cv2
    CV2_AVAILABLE = True
except Exception:
    cv2 = None
    CV2_AVAILABLE = False

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))

# Try to import backend components; if unavailable, provide lightweight stubs
try:
    from emotion_detector import EmotionDetector
    from music_player import MusicPlayer
    from config import EMOTION_WINDOW_DURATION, FPS
    BACKEND_AVAILABLE = True
except Exception:
    BACKEND_AVAILABLE = False

    class EmotionDetector:
        def __init__(self):
            pass
        def detect_emotion_frame(self):
            return None, None
        def get_stabilized_emotion(self, window_size_frames):
            return None
        def add_emotion_to_buffer(self, emotion):
            pass
        def release(self):
            pass

    class MusicPlayer:
        def __init__(self):
            pass
        def play_emotion_music(self, emotion):
            pass
        def stop_music(self):
            pass
        def next_song(self):
            pass
        def get_current_status(self):
            return {'emotion': None, 'song': None, 'is_playing': False}
        def cleanup(self):
            pass

    # Provide sensible defaults if config is missing
    EMOTION_WINDOW_DURATION = 1
    FPS = 20

app = Flask(__name__)
app.config['SECRET_KEY'] = 'emotion_music_secret'
socketio = SocketIO(app, cors_allowed_origins="*")

# Global instances
detector = None
player = None
current_emotion = None
emotion_buffer = []

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    global detector, player
    try:
        # Don't initialize detector automatically
        player = MusicPlayer()
        emit('status', {'message': 'Connected successfully - Press Start Detection to begin'})
    except Exception as e:
        emit('error', {'message': f'Failed to initialize: {str(e)}'})

import threading
detection_active = False
frame_count = 0
last_emotion = None
consecutive_count = 0

@socketio.on('start_detection')
def handle_start_detection():
    global detection_active, detector
    
    # Initialize detector only when start is pressed
    if not detector:
        try:
            detector = EmotionDetector()
        except Exception as e:
            emit('error', {'message': f'Failed to initialize detector: {str(e)}'})
            return
    
    detection_active = True
    threading.Thread(target=detection_loop, daemon=True).start()
    emit('status', {'message': 'Detection started'})

def detection_loop():
    global detector, player, current_emotion, frame_count, detection_active, last_emotion, consecutive_count
    
    try:
        while detection_active:
            frame, detected_emotion = detector.detect_emotion_frame()
            
            if frame is None:
                continue
            
            # Convert frame to base64
            _, buffer = cv2.imencode('.jpg', frame)
            frame_data = base64.b64encode(buffer).decode('utf-8')
            
            frame_count += 1
            
            # Track consecutive frames of same emotion
            if detected_emotion == last_emotion:
                consecutive_count += 1
            else:
                consecutive_count = 1
                last_emotion = detected_emotion
            
            print(f"Frame {frame_count}, Emotion: {detected_emotion}, Consecutive: {consecutive_count}")
            
            # Play music after 5 consecutive frames (0.5 seconds) of same emotion
            if consecutive_count >= 5 and detected_emotion != current_emotion and detected_emotion is not None:
                print(f"Playing music for emotion: {detected_emotion} (5 consecutive frames)")
                player.play_emotion_music(detected_emotion)
                current_emotion = detected_emotion
                
                socketio.emit('emotion_changed', {
                    'emotion': detected_emotion,
                    'song': player.get_current_status()['song']
                })
            
            # Send frame update
            socketio.emit('frame_update', {
                'frame': frame_data,
                'detected_emotion': detected_emotion,
                'current_emotion': current_emotion,
                'status': player.get_current_status()
            })
            
            socketio.sleep(0.05)  # 50ms delay
            
    except Exception as e:
        print(f"Detection error: {e}")
        socketio.emit('error', {'message': f'Detection error: {str(e)}'})

@socketio.on('stop_detection')
def handle_stop_detection():
    global detection_active, frame_count, consecutive_count, last_emotion
    detection_active = False
    frame_count = 0
    consecutive_count = 0
    last_emotion = None
    emit('status', {'message': 'Detection stopped'})

@socketio.on('stop_music')
def handle_stop_music():
    global player
    if player:
        player.stop_music()
    emit('status', {'message': 'Music stopped'})

@socketio.on('next_song')
def handle_next_song():
    global player
    if player:
        player.next_song()
        emit('status', {'message': 'Playing next song'})

@socketio.on('disconnect')
def handle_disconnect():
    global detector, player
    if detector:
        detector.release()
    if player:
        player.cleanup()

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)