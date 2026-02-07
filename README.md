# Emotion-Based Music Player using YOLO Facial Expression Detection

A real-time emotion detection system that automatically plays music based on your facial expressions using YOLO deep learning model and webcam input.

## 🎯 Project Overview

This application uses computer vision to detect facial expressions in real-time and automatically plays appropriate music from local playlists. The system analyzes your emotions for 5 seconds before changing music to avoid frequent song switches.

## 🚀 How It Works

1. **Webcam Activation**: Opens your default camera when the app starts
2. **Real-time Detection**: Uses a pre-trained YOLO model to detect facial expressions
3. **Emotion Stabilization**: Collects emotions for 5 seconds and selects the most frequent one
4. **Music Playback**: Automatically plays random songs from the detected emotion's playlist
5. **Visual Feedback**: Displays bounding boxes, emotion labels, and current status on screen

## 📁 Project Structure

```
emotion_music_player/
│
├── backend/
│   ├── app.py                 # Desktop application entry point
│   ├── emotion_detector.py    # YOLO webcam inference engine
│   ├── music_player.py        # Local playlist controller
│   └── config.py              # Configuration and emotion mappings
│
├── frontend/
│   ├── app.py                 # Flask web server
│   ├── templates/
│   │   └── index.html         # Main web interface
│   └── static/
│       ├── css/
│       │   └── style.css      # Musical theme styling
│       └── js/
│           └── app.js         # Interactive frontend logic
│
├── model/
│   └── best.pt                # YOLO trained model (place here)
│
├── playlists/
│   ├── happy/                 # Happy songs folder
│   ├── sad/                   # Sad songs folder
│   ├── angry/                 # Angry songs folder
│   ├── surprise/              # Surprise songs folder
│   └── neutral/               # Neutral songs folder
│
├── run_web.py                 # Web interface launcher
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🎵 Supported Emotions

- **Happy**: Upbeat, energetic music
- **Sad**: Melancholic, slow-tempo music  
- **Angry**: Intense, aggressive music
- **Surprise**: Dynamic, unexpected music
- **Neutral**: Calm, ambient music

## 🔧 Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Add YOLO Model

Place your trained YOLO model file named `best.pt` in the `model/` folder:

```
emotion_music_player/model/best.pt
```

### 3. Add Music Files

Add your music files to the respective emotion folders in `playlists/`:

**Supported formats**: `.mp3`, `.wav`, `.ogg`, `.m4a`

Example:
```
playlists/
├── happy/
│   ├── upbeat_song1.mp3
│   └── energetic_song2.wav
├── sad/
│   ├── melancholic_song1.mp3
│   └── slow_song2.mp3
└── ...
```

### 4. Run the Application

**Option A: Web Interface (Recommended)**
```bash
python run_web.py
```
Then open http://localhost:5000 in your browser

**Option B: Desktop Version**
```bash
cd backend
python app.py
```

## 🎮 Usage

1. **Start**: Run the application and allow camera access
2. **Position**: Sit in front of your webcam with good lighting
3. **Express**: Show different facial expressions naturally
4. **Listen**: Music will automatically change based on your detected emotion
5. **Exit**: Press 'q' to quit the application

## 🛠️ Tech Stack

- **Computer Vision**: OpenCV, Ultralytics YOLO
- **Audio Processing**: Pygame
- **Deep Learning**: PyTorch
- **Language**: Python 3.8+
- **Real-time Processing**: NumPy

## ⚙️ Configuration

Modify `backend/config.py` to customize:

- **Emotion window duration** (default: 5 seconds)
- **Confidence threshold** for detection
- **Supported audio formats**
- **Camera settings**

## 🔍 Troubleshooting

### Common Issues:

1. **"YOLO model not found"**
   - Ensure `best.pt` is in the `model/` folder
   - Check file permissions

2. **"Failed to open webcam"**
   - Check camera permissions
   - Ensure no other app is using the camera
   - Try changing `CAMERA_INDEX` in config.py

3. **"No songs found"**
   - Add music files to emotion folders
   - Check supported audio formats
   - Verify file permissions

4. **Poor emotion detection**
   - Ensure good lighting
   - Position face clearly in frame
   - Adjust `CONFIDENCE_THRESHOLD` in config.py

## 🎯 Features

### Core Features
- ✅ Real-time facial expression detection
- ✅ Emotion stabilization (5-second window)
- ✅ Automatic music switching
- ✅ Support for multiple audio formats
- ✅ Graceful error handling
- ✅ Comprehensive logging

### Web Interface Features
- 🌐 Interactive web dashboard
- 🎨 Musical-themed UI with animations
- 📊 Real-time emotion statistics
- 🎵 Animated music visualizer
- 📱 Responsive design (mobile-friendly)
- ⚡ Live video feed with overlays
- 🔄 Real-time status updates

## 📈 Performance

- **Detection Speed**: ~30 FPS on modern hardware
- **Emotion Accuracy**: Depends on YOLO model quality
- **Memory Usage**: ~200-500 MB
- **CPU Usage**: Moderate (depends on model size)

## 🔮 Future Enhancements

- Web interface for remote control
- Spotify/streaming service integration
- Multiple face detection support
- Emotion intensity-based volume control
- Custom playlist management UI

---

## 👨‍💻 Author

**Avnav Teotia**
- GitHub: [@Avnavteotia](https://github.com/Avnavteotia)

---

**Built with ❤️ for emotion-driven music experiences**