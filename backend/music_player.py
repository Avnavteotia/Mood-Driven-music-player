"""
Local music player for emotion-based playlist management
"""

import pygame
import os
import random
import logging
from config import EMOTION_FOLDERS, SUPPORTED_AUDIO_FORMATS, PROJECT_ROOT

class MusicPlayer:
    def __init__(self):
        """Initialize pygame mixer and music player"""
        try:
            pygame.mixer.quit()  # Quit any existing mixer
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.current_emotion = None
            self.current_song = None
            self.is_playing = False
            
            # Setup logging
            logging.basicConfig(level=logging.INFO)
            self.logger = logging.getLogger(__name__)
            self.logger.info("Pygame mixer initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize pygame mixer: {e}")
    
    def get_songs_for_emotion(self, emotion):
        """Get list of songs for given emotion"""
        # Convert to lowercase for consistency
        emotion = emotion.lower()
        
        if emotion not in EMOTION_FOLDERS:
            self.logger.warning(f"Unknown emotion: {emotion}")
            return []
        
        folder_path = os.path.join(PROJECT_ROOT, EMOTION_FOLDERS[emotion])
        
        if not os.path.exists(folder_path):
            self.logger.warning(f"Playlist folder not found: {folder_path}")
            return []
        
        songs = []
        for file in os.listdir(folder_path):
            if any(file.lower().endswith(ext) for ext in SUPPORTED_AUDIO_FORMATS):
                songs.append(os.path.join(folder_path, file))
        
        if not songs:
            self.logger.warning(f"No songs found in {folder_path}")
        
        return songs
    
    def play_emotion_music(self, emotion):
        """Play random song from emotion playlist"""
        # Convert to lowercase for consistency
        emotion = emotion.lower()
        
        if emotion == self.current_emotion and self.is_playing:
            return  # Already playing correct emotion music
        
        songs = self.get_songs_for_emotion(emotion)
        if not songs:
            self.logger.warning(f"No songs available for emotion: {emotion}")
            return
        
        # Stop current song
        self.stop_music()
        
        # Select random song
        selected_song = random.choice(songs)
        
        try:
            # Reinitialize mixer if needed
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            
            pygame.mixer.music.load(selected_song)
            pygame.mixer.music.play(0)  # Play once, no loop
            
            self.current_emotion = emotion
            self.current_song = os.path.basename(selected_song)
            self.is_playing = True
            
            self.logger.info(f"Playing {self.current_song} for emotion: {emotion}")
            
        except pygame.error as e:
            self.logger.error(f"Failed to play {selected_song}: {e}")
    
    def stop_music(self):
        """Stop current music playback"""
        if self.is_playing:
            pygame.mixer.music.stop()
            self.is_playing = False
            self.current_emotion = None
            self.current_song = None
            self.logger.info("Music stopped")
    
    def next_song(self):
        """Play next random song from current emotion"""
        if self.current_emotion:
            self.stop_music()
            self.play_emotion_music(self.current_emotion)
    
    def get_current_status(self):
        """Get current playback status"""
        return {
            'emotion': self.current_emotion,
            'song': self.current_song,
            'is_playing': self.is_playing
        }
    
    def cleanup(self):
        """Clean up pygame resources"""
        self.stop_music()
        try:
            pygame.mixer.quit()
        except:
            pass