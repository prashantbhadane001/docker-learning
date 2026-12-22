# Dockerfile

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/13.md)

Practice explaining this question in your own words.

### Translate your normal development steps

### Translate your normal development steps

If you can start the application from a clean Python environment, you already know most of the Dockerfile. Separate setup operations from the one command that should keep running.

| Local step | Dockerfile choice |
|---|---|
| Select Python 3.11 | FROM python:3.11-slim |
| Change to application directory | WORKDIR /app |
| Bring in the dependency list | COPY requirements.txt . |
| Install packages | RUN pip install --no-cache-dir -r requirements.txt |
| Bring in Python code | COPY app.py . |
| Start the process | CMD ["python", "app.py"] |
