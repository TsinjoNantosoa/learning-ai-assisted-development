# Quick Start Guide

## For Fresh Installation

```powershell
# 1. Navigate to project directory
cd c:\Projects\classification_dimage\01-todo

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run migrations
python manage.py migrate

# 6. Create superuser (optional)
python manage.py createsuperuser

# 7. Run tests
python manage.py test

# 8. Start server
python manage.py runserver
```

## For Existing Installation

```powershell
# 1. Navigate and activate
cd c:\Projects\classification_dimage\01-todo
.\venv\Scripts\Activate.ps1

# 2. Run server
python manage.py runserver
```

## Access Points

- **Main App:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
  - Username: `admin`
  - Password: `admin123`

## Useful Commands

```powershell
# Run tests
python manage.py test

# Run specific test
python manage.py test todoapp.tests.TODOModelTestCase

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Open Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

## Troubleshooting

### Error: No module named 'django'
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Error: No such table: todoapp_todo
```powershell
# Run migrations
python manage.py migrate
```

### Port already in use
```powershell
# Use different port
python manage.py runserver 8001
```

## Project Structure Quick Reference

```
todoapp/
├── models.py      # TODO model definition
├── views.py       # CRUD operations logic
├── urls.py        # URL routing for the app
├── admin.py       # Admin panel configuration
└── tests.py       # Test suite (16 tests)

templates/
├── base.html      # Base template with navbar
├── home.html      # TODO list view
├── todo_form.html # Create/edit form
└── todo_confirm_delete.html # Delete confirmation

todoproject/
├── settings.py    # Project settings
└── urls.py        # Project URL configuration
```
