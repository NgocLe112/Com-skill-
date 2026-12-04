@echo off
cd /d "%USERPROFILE%\Documents\ClaudeTools\VectCutAPI"
set PYTHONIOENCODING=utf-8
".venv\Scripts\python.exe" mcp_server.py
