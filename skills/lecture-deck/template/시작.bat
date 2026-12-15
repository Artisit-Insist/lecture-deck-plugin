@echo off
cd /d "%~dp0"
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY python --version >nul 2>nul && set "PY=python"
if not defined PY goto nopython
%PY% serve.py editor.html
pause
exit /b

:nopython
echo Python 3 is required. Install it from the page that opens, then run this file again.
start "" https://www.python.org/downloads/windows/
pause
