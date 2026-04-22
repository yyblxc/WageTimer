@echo off
setlocal
cd /d "%~dp0"

echo Installing PyInstaller...
python -m pip install -q "pyinstaller>=6.0"

echo Building single-file exe from WageTimer.spec...
python -m PyInstaller --noconfirm --clean WageTimer.spec

if errorlevel 1 (
  echo.
  echo Build failed.
  pause
  exit /b 1
)

echo.
echo OK: dist\WageTimer.exe
echo Copy only this file to another Windows PC and double-click to run ^(no Python needed^).
echo Requires 64-bit Windows 10 or later if you built with 64-bit Python.
pause
