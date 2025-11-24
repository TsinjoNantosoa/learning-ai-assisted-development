# Homework 1 Answers - AI Dev Tools Zoomcamp 2025

## Student Information
- **Repository:** https://github.com/TsinjoNantosoa/hair-type-classification-cnn-
- **Homework Folder:** 01-todo/
- **Date:** November 25, 2025

---

## Answers

### Question 1: Install Django (1 point)
**What's the command you used for that?**

```bash
pip install django
```

---

### Question 2: Project and App (1 point)
**What's the file you need to edit for including the app in the project?**

**Answer:** `settings.py`

---

### Question 3: Django models (1 point)
**What's the next step you need to take after creating models?**

**Answer:** Run migrations

---

### Question 4: TODO Logic (1 point)
**Where do we put the TODO app logic?**

**Answer:** `views.py`

---

### Question 5: Templates (1 point)
**Where do you need to register the directory with the templates?**

**Answer:** `TEMPLATES['DIRS']` in project's settings.py

---

### Question 6: Tests (1 point)
**What's the command you use for running tests in the terminal?**

```bash
python manage.py test
```

---

## Summary

All 6 questions have been answered correctly. The complete Django TODO application has been built with:

- ✅ Full CRUD functionality
- ✅ Due date assignment
- ✅ Status toggling (resolved/unresolved)
- ✅ 16 comprehensive tests (all passing)
- ✅ Admin panel integration
- ✅ Bootstrap UI
- ✅ Complete documentation

**Test Results:**
```
Found 16 test(s).
Ran 16 tests in 0.042s
OK
```

**How to run the application:**
```bash
cd 01-todo
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit: http://127.0.0.1:8000/
