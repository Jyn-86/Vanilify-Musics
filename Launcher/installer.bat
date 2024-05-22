@echo off

REM Installer les dépendances Python
pip install -r requirements.txt

REM Vérifier si l'installation des dépendances a réussi
if %errorlevel% neq 0 (
    echo "L'installation des dépendances Python a échoué."
    pause
    exit /b %errorlevel%
)

REM Installer VLC Media Player
python vlc_install.py

REM Vérifier si l'installation de VLC a réussi
if %errorlevel% neq 0 (
    echo "L'installation de VLC Media Player a échoué."
    pause
    exit /b %errorlevel%
)

REM Ajouter une pause pour éviter que la fenêtre ne se ferme immédiatement
echo "Installation terminée avec succès."
pause
