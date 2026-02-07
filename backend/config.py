"""
Configuration settings for the Emotion-Based Music Player
"""

import os

# Emotion to playlist folder mapping
EMOTION_FOLDERS = {
    'happy': 'playlists/happy',
    'sad': 'playlists/sad',
    'angry': 'playlists/angry',
    'surprise': 'playlists/surprise',
    'neutral': 'playlists/neutral'
}

# Emotion detection settings
EMOTION_WINDOW_DURATION = 2  # seconds
FPS = 15  # frames per second for emotion collection

# Model settings
MODEL_PATH = 'model/best.pt'
CONFIDENCE_THRESHOLD = 0.1

# Audio settings
SUPPORTED_AUDIO_FORMATS = ['.mp3', '.wav', '.ogg', '.m4a']

# Camera settings
CAMERA_INDEX = 0
WINDOW_NAME = 'Emotion-Based Music Player'

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))