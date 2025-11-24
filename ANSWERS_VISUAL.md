# 📝 HOMEWORK ANSWERS - Visual Summary

## AI Dev Tools Zoomcamp 2025 - Homework 1

---

## ❓ Question 1: Install Django

### Command used:
```bash
pip install django
```

### Details:
- Created virtual environment first: `python -m venv venv`
- Activated it: `.\venv\Scripts\Activate.ps1`
- Then installed Django with the command above
- Result: Django 5.2.8 installed successfully ✅

---

## ❓ Question 2: Project and App

### File to edit:
```
settings.py
```

### What was done:
Edited `todoproject/settings.py` and added `'todoapp'` to `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'todoapp',  # ← Added this
]
```

✅ Correct Answer: **settings.py**

---

## ❓ Question 3: Django Models

### Next step after creating models:
```
Run migrations
```

### Commands executed:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Output:
```
Migrations for 'todoapp':
  todoapp\migrations\0001_initial.py
    + Create model TODO

Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, todoapp
Running migrations:
  ...
  Applying todoapp.0001_initial... OK
```

✅ Correct Answer: **Run migrations**

---

## ❓ Question 4: TODO Logic

### Where to put TODO logic:
```
views.py
```

### What was implemented:
In `todoapp/views.py`:
- `TODOListView` - List all TODOs
- `TODOCreateView` - Create new TODO
- `TODOUpdateView` - Edit TODO
- `TODODeleteView` - Delete TODO
- `toggle_todo_status` - Toggle resolved status

✅ Correct Answer: **views.py**

---

## ❓ Question 5: Templates

### Where to register template directory:
```
TEMPLATES['DIRS'] in project's settings.py
```

### What was configured:
In `todoproject/settings.py`:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # ← Added this
        'APP_DIRS': True,
        ...
    },
]
```

### Templates created:
- ✅ `base.html` - Base template
- ✅ `home.html` - Main TODO list
- ✅ `todo_form.html` - Create/Edit form
- ✅ `todo_confirm_delete.html` - Delete confirmation

✅ Correct Answer: **TEMPLATES['DIRS'] in project's settings.py**

---

## ❓ Question 6: Tests

### Command to run tests:
```bash
python manage.py test
```

### Test results:
```
Found 16 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
................
----------------------------------------------------------------------
Ran 16 tests in 0.042s

OK
```

### Test coverage:
- ✅ 6 Model tests
- ✅ 10 View tests
- ✅ All scenarios covered:
  - CRUD operations
  - Status toggling
  - Filtering
  - Edge cases

✅ Correct Answer: **python manage.py test**

---

## 📊 Summary Table

| # | Question | Answer | Status |
|---|----------|--------|--------|
| 1 | Install Django command | `pip install django` | ✅ |
| 2 | File to include app | `settings.py` | ✅ |
| 3 | Next step after models | Run migrations | ✅ |
| 4 | Where to put logic | `views.py` | ✅ |
| 5 | Where to register templates | `TEMPLATES['DIRS']` in settings.py | ✅ |
| 6 | Command to run tests | `python manage.py test` | ✅ |

---

## ✅ Verification Checklist

- [x] Django installed successfully
- [x] Project created: `todoproject`
- [x] App created: `todoapp`
- [x] App added to INSTALLED_APPS
- [x] Models created and migrated
- [x] Views implemented (CRUD)
- [x] Templates created and configured
- [x] Tests written (16 tests)
- [x] All tests passing
- [x] Admin panel configured
- [x] Application running at http://127.0.0.1:8000/
- [x] Documentation complete

---

## 🎯 Final Score: 6/6 Points

**Status: READY FOR SUBMISSION** ✅

---

## 📁 Submission Details

**Repository:** https://github.com/TsinjoNantosoa/hair-type-classification-cnn-  
**Folder:** 01-todo/  
**Submit to:** https://courses.datatalks.club/ai-dev-tools-2025/homework/hw1

---

Built with AI assistance for **AI Dev Tools Zoomcamp 2025** by DataTalks.Club
