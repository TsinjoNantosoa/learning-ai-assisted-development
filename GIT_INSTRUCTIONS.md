# Git Commands for Submission

## Initialize Git (if not already done in the root)

```bash
# Navigate to the project root
cd c:\Projects\classification_dimage

# Check if git is initialized
git status

# If not initialized, init git
git init

# Add remote (replace with your repo URL)
git remote add origin https://github.com/TsinjoNantosoa/hair-type-classification-cnn-.git
```

## Commit the TODO Project

```bash
# Add all files in 01-todo folder
git add 01-todo/

# Commit with meaningful message
git commit -m "Add Homework 1: Django TODO Application for AI Dev Tools Zoomcamp 2025"

# Push to GitHub
git push origin main
```

## Files to be committed

The following structure will be committed:

```
01-todo/
├── .gitignore
├── README.md
├── HOMEWORK_ANSWERS.md
├── SUMMARY.md
├── QUICKSTART.md
├── requirements.txt
├── manage.py
├── db.sqlite3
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
│       ├── __init__.py
│       └── 0001_initial.py
└── templates/
    ├── base.html
    ├── home.html
    ├── todo_form.html
    └── todo_confirm_delete.html
```

Note: `venv/` folder will be ignored by `.gitignore`

## Verify Before Submission

```bash
# Check what will be committed
git status

# View the diff
git diff --cached

# View commit history
git log --oneline

# Get the GitHub URL for the 01-todo folder
# It should be something like:
# https://github.com/TsinjoNantosoa/hair-type-classification-cnn-/tree/main/01-todo
```

## Submission URL Format

Submit the folder URL to the homework form:
```
https://github.com/TsinjoNantosoa/hair-type-classification-cnn-/tree/main/01-todo
```

## Post-Submission Checklist

- [ ] Code committed to GitHub
- [ ] Folder URL is accessible
- [ ] README.md is visible on GitHub
- [ ] HOMEWORK_ANSWERS.md contains all answers
- [ ] All tests pass
- [ ] Application runs successfully
- [ ] Submitted URL to homework form: https://courses.datatalks.club/ai-dev-tools-2025/homework/hw1
