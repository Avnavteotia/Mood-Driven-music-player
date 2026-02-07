// Interactive Frontend JavaScript
class EmotionMusicApp {
    constructor() {
        this.socket = io();
        this.isDetecting = false;
        this.emotionCounts = {
            happy: 0, sad: 0, angry: 0, surprise: 0, neutral: 0
        };
        this.init();
    }

    init() {
        this.setupSocketEvents();
        this.setupUIEvents();
        this.updateConnectionStatus('disconnected');
    }

    setupSocketEvents() {
        this.socket.on('connect', () => {
            this.updateConnectionStatus('connected');
            this.updateStatus('Connected to server');
        });

        this.socket.on('disconnect', () => {
            this.updateConnectionStatus('disconnected');
            this.updateStatus('Disconnected from server');
        });

        this.socket.on('frame_update', (data) => {
            if (this.isDetecting) {
                this.updateVideoFeed(data.frame);
                this.updateEmotionDisplay(data.detected_emotion);
                this.updateMusicPlayer(data.status);
                
                if (data.detected_emotion) {
                    this.updateEmotionStats(data.detected_emotion);
                }
            }
        });

        this.socket.on('emotion_changed', (data) => {
            this.showEmotionChange(data.emotion, data.song);
            this.updateAlbumArt(data.emotion);
        });

        this.socket.on('error', (data) => {
            this.updateStatus(`Error: ${data.message}`, 'error');
        });

        this.socket.on('status', (data) => {
            this.updateStatus(data.message);
        });
    }

    setupUIEvents() {
        document.getElementById('startBtn').addEventListener('click', () => {
            this.startDetection();
        });

        document.getElementById('stopBtn').addEventListener('click', () => {
            this.stopDetection();
        });
        
        document.getElementById('stopMusicBtn').addEventListener('click', () => {
            this.stopMusic();
        });
        
        document.getElementById('nextSongBtn').addEventListener('click', () => {
            this.nextSong();
        });
    }

    startDetection() {
        if (!this.isDetecting) {
            this.socket.emit('start_detection');
            this.isDetecting = true;
            this.updateButtons();
            this.updateStatus('Starting emotion detection...');
            this.startVisualizer();
        }
    }

    stopDetection() {
        if (this.isDetecting) {
            this.socket.emit('stop_detection');
            this.isDetecting = false;
            this.updateButtons();
            this.updateStatus('Detection stopped');
            this.stopVisualizer();
        }
    }
    
    stopMusic() {
        this.socket.emit('stop_music');
        this.updateStatus('Music stopped');
    }
    
    nextSong() {
        this.socket.emit('next_song');
        this.updateStatus('Playing next song');
    }

    updateButtons() {
        const startBtn = document.getElementById('startBtn');
        const stopBtn = document.getElementById('stopBtn');
        
        startBtn.disabled = this.isDetecting;
        stopBtn.disabled = !this.isDetecting;
    }

    updateVideoFeed(frameData) {
        const videoFeed = document.getElementById('videoFeed');
        videoFeed.src = `data:image/jpeg;base64,${frameData}`;
    }

    updateEmotionDisplay(emotion) {
        const emotionDisplay = document.getElementById('emotionDisplay');
        const icon = emotionDisplay.querySelector('i');
        const text = emotionDisplay.querySelector('span');
        
        if (emotion) {
            text.textContent = emotion.charAt(0).toUpperCase() + emotion.slice(1);
            emotionDisplay.className = `emotion-display emotion-${emotion}`;
            icon.className = this.getEmotionIcon(emotion);
        } else {
            text.textContent = 'No face detected';
            emotionDisplay.className = 'emotion-display';
            icon.className = 'fas fa-search';
        }
    }

    updateMusicPlayer(status) {
        const currentEmotion = document.getElementById('currentEmotion');
        const currentSong = document.getElementById('currentSong');
        
        if (status.emotion) {
            currentEmotion.textContent = status.emotion.charAt(0).toUpperCase() + status.emotion.slice(1);
        }
        
        if (status.song) {
            currentSong.textContent = status.song;
        }
    }

    updateAlbumArt(emotion) {
        const emotionIcon = document.getElementById('emotionIcon');
        const albumArt = emotionIcon.parentElement;
        
        emotionIcon.innerHTML = `<i class="${this.getEmotionIcon(emotion)}"></i>`;
        albumArt.style.background = this.getEmotionGradient(emotion);
    }

    updateEmotionStats(emotion) {
        if (this.emotionCounts.hasOwnProperty(emotion.toLowerCase())) {
            this.emotionCounts[emotion.toLowerCase()]++;
            const statItem = document.querySelector(`[data-emotion="${emotion.toLowerCase()}"] .count`);
            if (statItem) {
                statItem.textContent = this.emotionCounts[emotion.toLowerCase()];
                this.animateStatUpdate(statItem);
            }
        }
    }

    animateStatUpdate(element) {
        element.style.transform = 'scale(1.2)';
        element.style.color = '#feca57';
        setTimeout(() => {
            element.style.transform = 'scale(1)';
            element.style.color = '';
        }, 300);
    }

    showEmotionChange(emotion, song) {
        this.updateStatus(`Emotion changed to ${emotion} - Playing: ${song}`);
        
        // Flash effect
        const musicPlayer = document.querySelector('.music-player');
        musicPlayer.style.background = 'rgba(255,255,255,0.3)';
        setTimeout(() => {
            musicPlayer.style.background = '';
        }, 500);
    }

    updateConnectionStatus(status) {
        const icon = document.getElementById('connectionIcon');
        const text = document.getElementById('connectionText');
        
        icon.className = `fas fa-circle ${status}`;
        text.textContent = status.charAt(0).toUpperCase() + status.slice(1);
    }

    updateStatus(message, type = 'info') {
        const statusMessage = document.getElementById('statusMessage');
        statusMessage.textContent = message;
        
        statusMessage.className = type === 'error' ? 'error' : '';
        
        // Auto-clear after 5 seconds
        setTimeout(() => {
            if (statusMessage.textContent === message) {
                statusMessage.textContent = 'Ready';
            }
        }, 5000);
    }

    startVisualizer() {
        const bars = document.querySelectorAll('.bar');
        bars.forEach(bar => {
            bar.style.animationPlayState = 'running';
        });
    }

    stopVisualizer() {
        const bars = document.querySelectorAll('.bar');
        bars.forEach(bar => {
            bar.style.animationPlayState = 'paused';
        });
    }

    getEmotionIcon(emotion) {
        const icons = {
            happy: 'fas fa-laugh',
            sad: 'fas fa-sad-tear',
            angry: 'fas fa-angry',
            surprise: 'fas fa-surprise',
            neutral: 'fas fa-meh'
        };
        return icons[emotion] || 'fas fa-music';
    }

    getEmotionGradient(emotion) {
        const gradients = {
            happy: 'linear-gradient(45deg, #ff9a9e, #fecfef)',
            sad: 'linear-gradient(45deg, #a8edea, #fed6e3)',
            angry: 'linear-gradient(45deg, #ff6b6b, #ee5a24)',
            surprise: 'linear-gradient(45deg, #a8e6cf, #dcedc1)',
            neutral: 'linear-gradient(45deg, #d299c2, #fef9d7)'
        };
        return gradients[emotion] || 'linear-gradient(45deg, #ff9a9e, #fecfef)';
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new EmotionMusicApp();
});