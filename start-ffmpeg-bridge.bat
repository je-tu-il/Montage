@echo off
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  python ffmpeg-bridge.py
  goto :eof
)
where py >nul 2>nul
if %errorlevel%==0 (
  py ffmpeg-bridge.py
  goto :eof
)
echo Python est requis pour lancer le bridge FFmpeg.
pause
