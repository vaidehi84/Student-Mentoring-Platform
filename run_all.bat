@echo off
setlocal enabledelayedexpansion
if not exist venv\Scripts\activate.bat (
    python -m virtualenv venv
)
call venv\Scripts\activate.bat
pip install -r requirements.txt
npm install
python manage.py makemigrations
python manage.py migrate
start cmd /k "python manage.py runserver"
start cmd /k "npm start"
cd frontend && start cmd /k "python -m http.server 3000"
endlocal
