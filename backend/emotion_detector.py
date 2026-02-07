"""
YOLO-based emotion detection from webcam feed
"""

import cv2
import numpy as np
from ultralytics import YOLO
from collections import Counter
import os
from config import MODEL_PATH, CONFIDENCE_THRESHOLD, PROJECT_ROOT

class EmotionDetector:
    def __init__(self):
        """Initialize YOLO model and webcam"""
        model_full_path = os.path.join(PROJECT_ROOT, MODEL_PATH)
        if not os.path.exists(model_full_path):
            raise FileNotFoundError(f"YOLO model not found at {model_full_path}")
        
        self.model = YOLO(model_full_path)
        self.cap = cv2.VideoCapture(0)
        self.emotion_buffer = []
        
        if not self.cap.isOpened():
            raise RuntimeError("Failed to open webcam")
    
    def detect_emotion_frame(self):
        """Detect emotion in current frame"""
        ret, frame = self.cap.read()
        if not ret:
            return None, None
        
        # Run YOLO inference
        results = self.model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        
        detected_emotion = None
        
        # Process detections
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    # Get bounding box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # Get emotion label
                    emotion_label = self.model.names[class_id]
                    detected_emotion = emotion_label
                    
                    # Draw bounding box and label
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    label_text = f"{emotion_label}: {confidence:.2f}"
                    cv2.putText(frame, label_text, (x1, y1-10), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        return frame, detected_emotion
    
    def get_stabilized_emotion(self, window_size_frames):
        """Get most frequent emotion over a time window"""
        if len(self.emotion_buffer) < window_size_frames:
            return None
        
        # Get emotions from the last window
        recent_emotions = self.emotion_buffer[-window_size_frames:]
        valid_emotions = [e for e in recent_emotions if e is not None]
        
        if not valid_emotions:
            return None
        
        # Return most common emotion
        emotion_counts = Counter(valid_emotions)
        return emotion_counts.most_common(1)[0][0]
    
    def add_emotion_to_buffer(self, emotion):
        """Add detected emotion to buffer"""
        self.emotion_buffer.append(emotion)
        # Keep buffer size manageable
        if len(self.emotion_buffer) > 1000:
            self.emotion_buffer = self.emotion_buffer[-500:]
    
    def release(self):
        """Release webcam resources"""
        self.cap.release()
        cv2.destroyAllWindows()