@echo off
setlocal
py -3 -I -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1
if not errorlevel 1 (
  py -3 -I -B "%~dp0tools\release\serve.py" %*
  goto done
)
python -I -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1
if not errorlevel 1 (
  python -I -B "%~dp0tools\release\serve.py" %*
  goto done
)
echo Python 3.9 or newer is required. Install it from https://www.python.org/downloads/windows/.
pause
exit /b 1

:done
set "reading_status=%errorlevel%"
if not "%reading_status%"=="0" pause
exit /b %reading_status%
