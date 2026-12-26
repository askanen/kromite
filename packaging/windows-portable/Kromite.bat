@echo off
if not exist "%~dp0chrome-win\chrome.exe" call "%~dp0Update.bat"
if not exist "%~dp0chrome-win\chrome.exe" exit /b 1
start "" "%~dp0chrome-win\chrome.exe" --user-data-dir="%~dp0data" --no-default-browser-check %*
