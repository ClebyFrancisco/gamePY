@echo off
echo Ativando ambiente virtual...
call venv\Scripts\activate.bat
echo Ambiente virtual ativado!
echo.
echo Para instalar as dependencias, execute:
echo pip install -r requirements.txt
echo.
echo Para executar o jogo, execute:
echo pgzrun game.py
echo.
cmd /k

