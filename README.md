# AI-Based Code Review and Bug Detection System

A Python + Streamlit starter project that checks source code for common bugs, risky patterns, and maintainability issues.

## Features
- Upload a Python file or paste code.
- Detect syntax errors and direct division by zero.
- Flag use of eval() and possible hardcoded passwords.
- Identify bare except clauses, missing function docstrings, and long lines.
- Show suggested fixes and download a Markdown report.

## Setup (Windows)
```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Upload to GitHub
Create an empty GitHub repository, then run:
```bash
git init
git add .
git commit -m "Add code review and bug detection system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/REPOSITORY-NAME.git
git push -u origin main
```
Replace the URL with your repository URL.

## Important note
This version uses explainable static-analysis rules; it is not a trained AI model and cannot detect every bug. For a stronger portfolio project, add an optional LLM explanation layer, support more languages, add GitHub Actions, and build a test benchmark.
