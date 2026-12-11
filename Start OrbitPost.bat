@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 server.py
  goto end
)
where python >nul 2>nul
if not errorlevel 1 (
  python server.py
  goto end
)
echo Python 3.10 or newer is required. Download it from https://www.python.org/downloads/
echo During installation, select Add Python to PATH, then open this file again.
:end
pause
