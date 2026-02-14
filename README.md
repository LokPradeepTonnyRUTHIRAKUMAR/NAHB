# NAHB – Not Another Hero's Book

## Description
A web application inspired by Choose Your Own Adventure books.

Architecture:
- Flask → REST API for story storage
- Django → Web application for UI and gameplay tracking

Story content is stored in Flask.
Gameplay records are stored in Django.

## How to Run

### Run Flask
cd flask_api
python3 -m venv venv
source venv/bin/activate
pip install flask flask-sqlalchemy flask-cors
python3 app.py

### Run Django
cd django_app
python3 -m venv venv
source venv/bin/activate
pip install django requests
python3 manage.py migrate
python3 manage.py runserver

Django runs on http://127.0.0.1:8000
Flask runs on http://127.0.0.1:5000
