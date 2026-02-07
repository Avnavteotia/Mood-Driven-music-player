"""
Launch script for the web-based Emotion Music Player
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay"""
    webbrowser.open('http://localhost:5000')

def main():
    """Main launcher for web interface"""
    print("🎵 Emotion-Based Music Player - Web Interface")
    print("=" * 50)
    print("Starting web server...")
    
    # Add backend to Python path
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    sys.path.insert(0, backend_dir)
    
    # Add frontend to Python path
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    sys.path.insert(0, frontend_dir)
    
    # Open browser after 2 seconds
    Timer(2.0, open_browser).start()
    
    # Import and run Flask app
    try:
        from frontend.app import socketio, app
        print("✅ Server starting at http://localhost:5000")
        print("📱 Browser will open automatically")
        print("🛑 Press Ctrl+C to stop")
        print("-" * 50)
        
        socketio.run(app, debug=False, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please ensure all dependencies are installed:")
        print("pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    main()