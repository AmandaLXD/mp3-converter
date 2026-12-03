@echo off
REM Double-click me to open the MP3 Converter in your browser.
REM Close this window when you're done to stop it.

cd /d "%~dp0"

echo.
echo   ===============================================
echo      MP3 CONVERTER
echo      Keep this window open while you convert.
echo   ===============================================

where py >nul 2>nul
if %errorlevel%==0 (py -3 server.py) else (python server.py)

REM Only reached if the converter stopped or could not start.
echo.
echo   The converter has stopped.
echo   If you did not close it yourself, screenshot this window and send it to the person who shared this app with you.
echo.
pause
