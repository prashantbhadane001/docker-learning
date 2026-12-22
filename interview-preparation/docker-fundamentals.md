# Docker Fundamentals

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/01.md)

Practice explaining this question in your own words.

**What problem does Docker solve?**

### Start with the workflow you already know

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

These are typical steps in an existing FastAPI project. For the Docker exercise below, there is no project to install. Docker supplies the interpreter.
