@echo off
echo Testando instalacao...
venv\Scripts\python.exe -c "import pgzero; print('PgZero OK')"
if errorlevel 1 (
    echo ERRO: PgZero nao esta instalado!
    echo Instalando dependencias...
    venv\Scripts\python.exe -m pip install -r requirements.txt
)
echo.
echo Tentando executar o jogo...
venv\Scripts\pgzrun.exe game.py





