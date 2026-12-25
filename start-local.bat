@echo off
cd /d "%~dp0"
echo Open http://127.0.0.1:8083/ in your browser. Press Ctrl+C to stop.
python -m http.server 8083 --bind 127.0.0.1 --directory docs
pause
