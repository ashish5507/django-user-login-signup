# My Django Project

A Django web application with user registration and authentication.

## Features
- User registration
- User login/logout
- Feature listing

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install django
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Run server:
```bash
python manage.py runserver
```

## Usage

- Register: http://localhost:8000/register
- Login: http://localhost:8000/login
