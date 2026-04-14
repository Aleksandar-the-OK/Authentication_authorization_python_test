# Authentication & Authorization System

This project is a Django-based backend implementing a custom JWT Authentication system   and Role-Based Access Control (RBAC)  

# How to Run

#### 1. Clone the repository
#### 2. Create virtual environment
    python -m venv venv 
    source venv/bin/activate

#### 3. Install dependencies
    pip install django djangorestframework bcrypt PyJWT

#### 4. Apply migrations
    python manage.py makemigrations
    python manage.py migrate
note:
project uses SQLite, the default setup from Django

#### 5. Run the server
    python manage.py runserver
    The API will be available at:
    http://127.0.0.1:8000/

#### Run Tests

    python manage.py test
