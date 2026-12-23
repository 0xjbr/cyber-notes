@echo off
chcp 65001 >nul
cd /d "%~dp0"
uv run notes.py %*
if errorlevel 1 pause
