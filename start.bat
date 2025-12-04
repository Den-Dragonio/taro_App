@echo off
TITLE Mystic Tarot Launcher
echo ==========================================
echo      ЗАПУСК МІСТИЧНОГО ТАРО...
echo ==========================================

:: 1. Перевірка, чи встановлений Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ПОМИЛКА: Python не знайдено!
    echo Будь ласка, встановіть Python з сайту python.org (поставте галочку "Add to PATH")
    pause
    exit
)

:: 2. Перевірка віртуального середовища
if not exist "venv" (
    echo [1/3] Створення віртуального середовища...
    python -m venv venv
)

:: 3. Активація середовища
echo [2/3] Активація...
call venv\Scripts\activate

:: 4. Встановлення бібліотек (якщо нові)
echo [3/3] Перевірка та оновлення бібліотек...
pip install -r requirements.txt >nul 2>&1

:: 5. Запуск програми
echo.
echo ЗАПУСК ДОДАТКА!
echo (Не закривайте це чорне вікно, поки гра працює)
echo.
python main.py

:: 6. Якщо сталася помилка - не закривати вікно одразу
if %errorlevel% neq 0 (
    echo.
    echo ==========================================
    echo ЩОСЬ ПІШЛО НЕ ТАК!
    echo Прочитайте помилку вище.
    echo ==========================================
    pause
)