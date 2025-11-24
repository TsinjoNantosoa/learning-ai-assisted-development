# Homework 1: AI-Assisted Django TODO Application

This project is a complete TODO application built with Django as part of the AI Dev Tools Zoomcamp 2025.

## Features

- ✅ Create, edit, and delete TODO items
- ✅ Assign due dates to TODOs
- ✅ Mark TODOs as resolved/completed
- ✅ Filter TODOs by status (All, Active, Completed)
- ✅ Admin panel integration
- ✅ Comprehensive test coverage
- ✅ Responsive Bootstrap UI

## Project Structure

```
01-todo/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── todoproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── todoapp/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── tests.py
│   └── migrations/
└── templates/
    ├── base.html
    ├── home.html
    ├── todo_form.html
    └── todo_confirm_delete.html
```

## Homework Questions & Answers

### Question 1: Install Django (1 point)
**What's the command you used for that?**

**Answer:** `pip install django`

This command installs Django in the virtual environment. I created a virtual environment first with `python -m venv venv` and activated it before installing Django.

---

### Question 2: Project and App (1 point)
**What's the file you need to edit to include the app in the project?**

**Answer:** `settings.py`

To include the `todoapp` in the Django project, I edited `todoproject/settings.py` and added `'todoapp'` to the `INSTALLED_APPS` list:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'todoapp',  # Added this line
]
```

---

### Question 3: Django models (1 point)
**What's the next step you need to take after creating models?**

**Answer:** Run migrations

After creating the TODO model in `models.py`, the next steps are:
1. `python manage.py makemigrations` - Creates migration files
2. `python manage.py migrate` - Applies migrations to the database

The TODO model includes:
- `title` - CharField for TODO title
- `description` - TextField for detailed description
- `due_date` - DateTimeField for due date
- `is_resolved` - BooleanField for completion status
- `created_at` and `updated_at` - Auto-generated timestamps

---

### Question 4: TODO Logic (1 point)
**Where do we put the TODO app logic?**

**Answer:** `views.py`

The business logic for the TODO app is implemented in `todoapp/views.py`. This file contains:
- `TODOListView` - Display all TODOs with filtering
- `TODOCreateView` - Create new TODOs
- `TODOUpdateView` - Edit existing TODOs
- `TODODeleteView` - Delete TODOs
- `toggle_todo_status` - Toggle resolved status

---

### Question 5: Templates (1 point)
**Where do you need to register the directory with the templates?**

**Answer:** `TEMPLATES['DIRS']` in project's settings.py

In `todoproject/settings.py`, I configured the templates directory:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Added this
        'APP_DIRS': True,
        ...
    },
]
```

Created templates:
- `base.html` - Base template with navigation and Bootstrap styling
- `home.html` - Main TODO list view
- `todo_form.html` - Form for creating/editing TODOs
- `todo_confirm_delete.html` - Confirmation page for deletion

---

### Question 6: Tests (1 point)
**What's the command you use for running tests in the terminal?**

**Answer:** `python manage.py test`

The test suite includes 16 comprehensive tests covering:
- Model creation and methods
- CRUD operations (Create, Read, Update, Delete)
- Status toggling
- Filtering by resolved status
- Empty state handling
- URL routing

All tests pass successfully:
```
Found 16 test(s).
Creating test database for alias 'default'...
................
----------------------------------------------------------------------
Ran 16 tests in 0.042s

OK
```

---

## Installation & Setup

### 1. Create and activate virtual environment
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
```

### 2. Install Django
```bash
pip install django
```

### 3. Create project and app
```bash
django-admin startproject todoproject .
python manage.py startapp todoapp
```

### 4. Configure settings
Add `'todoapp'` to `INSTALLED_APPS` in `settings.py`

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create superuser
```bash
python manage.py createsuperuser
```

### 7. Run tests
```bash
python manage.py test
```

### 8. Run the development server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## Usage

### Main Features:
- **View TODOs**: Navigate to homepage to see all TODOs
- **Create TODO**: Click "Add New TODO" button
- **Edit TODO**: Click "Edit" button on any TODO
- **Delete TODO**: Click "Delete" button and confirm
- **Toggle Status**: Click "Complete" or "Reopen" to change status
- **Filter TODOs**: Use filter buttons (All/Active/Completed)

### Admin Panel:
Access at http://127.0.0.1:8000/admin/
- Username: admin
- Password: admin123

## Testing Scenarios Covered

1. **Model Tests:**
   - TODO creation
   - String representation
   - Mark as resolved/unresolved
   - Ordering by creation date

2. **View Tests:**
   - List view rendering
   - Filter by status
   - Create TODO (GET and POST)
   - Update TODO (GET and POST)
   - Delete TODO (GET and POST)
   - Toggle status functionality
   - TODO with due date
   - Empty list handling

## Technologies Used

- **Django 5.2.8** - Web framework
- **Python 3.x** - Programming language
- **SQLite** - Database
- **Bootstrap 5.3** - CSS framework
- **Django Test Framework** - Testing

## Project Timeline

- **Created:** November 25, 2025
- **Due Date:** November 28, 2025
- **Course:** AI Dev Tools Zoomcamp 2025
- **Organization:** DataTalks.Club

## Key Learnings

This project demonstrated:
- Setting up Django projects with AI assistance
- Understanding Django's MTV (Model-Template-View) architecture
- Implementing CRUD operations
- Writing comprehensive tests
- Using Django's admin interface
- Template inheritance and Bootstrap integration

## Future Enhancements

Potential improvements:
- User authentication and authorization
- TODO categories/tags
- Priority levels
- Search functionality
- Export/import TODOs
- Email notifications for due dates
- REST API endpoints

## Author

Built with AI assistance as part of the AI Dev Tools Zoomcamp 2025.

## License

Educational project for learning purposes.
