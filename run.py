"""
Alternative entry point for running the server
"""
import uvicorn
import sys
import webbrowser
import threading
import time

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)  # Wait for server to start
    webbrowser.open('http://localhost:8000')

if __name__ == "__main__":
    # Disable reload when running as executable
    is_frozen = getattr(sys, 'frozen', False)
    
    # Open browser in a separate thread
    if is_frozen:
        browser_thread = threading.Thread(target=open_browser, daemon=True)
        browser_thread.start()
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=not is_frozen,  # Only reload in development
        log_level="info"
    )
