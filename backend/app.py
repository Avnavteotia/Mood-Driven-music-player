"""
Main application for Emotion-Based Music Player
"""

import cv2
import time
import logging
from emotion_detector import EmotionDetector
from music_player import MusicPlayer
from config import EMOTION_WINDOW_DURATION, FPS, WINDOW_NAME

class EmotionMusicApp:
    def __init__(self):
        """Initialize the emotion-based music player"""
        self.detector = EmotionDetector()
        self.player = MusicPlayer()
        self.last_emotion_change = time.time()
        self.current_stable_emotion = None
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        self.logger.info("Emotion-Based Music Player initialized")
    
    def run(self):
        """Main application loop"""
        try:
            self.logger.info("Starting emotion detection and music playback...")
            
            frame_count = 0
            window_frames = int(EMOTION_WINDOW_DURATION * FPS)
            
            while True:
                # Detect emotion in current frame
                frame, detected_emotion = self.detector.detect_emotion_frame()
                
                if frame is None:
                    self.logger.error("Failed to capture frame")
                    break
                
                # Add emotion to buffer
                self.detector.add_emotion_to_buffer(detected_emotion)
                frame_count += 1
                
                # Check for stabilized emotion every window duration
                if frame_count >= window_frames:
                    stable_emotion = self.detector.get_stabilized_emotion(window_frames)
                    
                    if stable_emotion and stable_emotion != self.current_stable_emotion:
                        self.logger.info(f"Emotion changed to: {stable_emotion}")
                        self.player.play_emotion_music(stable_emotion)
                        self.current_stable_emotion = stable_emotion
                        self.last_emotion_change = time.time()
                    
                    frame_count = 0  # Reset counter
                
                # Display current status on frame
                self.display_status(frame)
                
                # Show frame
                cv2.imshow(WINDOW_NAME, frame)
                
                # Check for exit
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    self.logger.info("Exit requested by user")
                    break
                
                # Control frame rate
                time.sleep(1/FPS)
        
        except KeyboardInterrupt:
            self.logger.info("Application interrupted by user")
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
        finally:
            self.cleanup()
    
    def display_status(self, frame):
        """Display current status on video frame"""
        status = self.player.get_current_status()
        
        # Display current emotion and song
        y_offset = 30
        if status['emotion']:
            emotion_text = f"Current Emotion: {status['emotion']}"
            cv2.putText(frame, emotion_text, (10, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            y_offset += 30
        
        if status['song']:
            song_text = f"Playing: {status['song']}"
            cv2.putText(frame, song_text, (10, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
            y_offset += 25
        
        # Display instructions
        instruction_text = "Press 'q' to quit"
        cv2.putText(frame, instruction_text, (10, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
    
    def cleanup(self):
        """Clean up resources"""
        self.logger.info("Cleaning up resources...")
        self.detector.release()
        self.player.cleanup()
        self.logger.info("Application closed successfully")

def main():
    """Main entry point"""
    try:
        app = EmotionMusicApp()
        app.run()
    except Exception as e:
        logging.error(f"Failed to start application: {e}")
        print(f"Error: {e}")
        print("\nPlease ensure:")
        print("1. YOLO model (best.pt) is placed in the model/ folder")
        print("2. Webcam is connected and accessible")
        print("3. Music files are placed in respective emotion folders")

if __name__ == "__main__":
    main()