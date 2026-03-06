@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo === Підготовка Fruit Slot до push на GitHub ===
echo.
if not exist .git (
    git init
    echo Git репозиторій створено.
) else (
    echo Репозиторій вже існує.
)
git add .
git status
echo.
set /p OK="Зробити commit? (y/n): "
if /i "%OK%" neq "y" goto :eof
git commit -m "Fruit Slot"
echo.
echo === Далі зроби вручну ===
echo 1. На github.com створи репо fruit-slot (БЕЗ README), потім:
echo    git remote add origin https://github.com/Bigpersik/fruit-slot.git
echo    git branch -M main
echo    git push -u origin main
echo 2. Render: New - Web Service, підключи репо, Build/Start як у ЩО_ЗРОБИТИ_ТОБІ.md
echo 3. Vercel: Add Project, Root = static, змінна VITE_API_URL = посилання з Render
echo    Детально: ЩО_ЗРОБИТИ_ТОБІ.md
echo.
pause
