@echo off
echo Installing required packages...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Installation failed.
    echo Please install manually: pip install Pillow
    pause
    exit /b 1
)
echo.
echo Done! You can now use icon_changer.py
pause