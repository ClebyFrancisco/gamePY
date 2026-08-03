@echo off
echo ========================================
echo   Point-and-Click Adventure Game
echo ========================================
echo.
echo Ativando ambiente virtual...
call venv\Scripts\activate.bat
echo.
echo Executando o jogo...
echo.
venv\Scripts\pgzrun.exe game.py
if errorlevel 1 (
    echo.
    echo Erro ao executar o jogo!
    echo Certifique-se de que o pgzero esta instalado: pip install -r requirements.txt
    pause
)

