# Installation Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/01.md)

### Why requirements.txt sometimes falls short

```python
import pytesseract
from PIL import Image

text = pytesseract.image_to_string(Image.open("document.png"))
print(text)
```

Installing Pillow and pytesseract allows imports. When the function launches the native program, a missing executable can produce TesseractNotFoundError. PDF rendering may likewise need Poppler, audio processing may need FFmpeg, and file identification can need libmagic.

```mermaid
flowchart TD
    A[Python OCR application] --> B[pytesseract wrapper]
    B --> C[Tesseract executable]
    C --> D[Language files]
    C --> E[System libraries]
```


A teammate installs your OCR project's Python dependencies. The import succeeds, but reading a scanned invoice fails. The Python wrapper expects the Tesseract executable and language files on the machine. A requirements file alone cannot supply those system tools.

A Docker image can package the Python interpreter, the wrapper, system tools and code together. A container runs a process from that image. External services, input files and compatible hardware still matter.



### Try two Python runtimes

```powershell
python --version
docker run --name d01-py311 python:3.11-slim python --version
docker run --name d01-py312 python:3.12-slim python --version
docker ps -a --filter "name=d01-"
python --version
```

The first Python command uses your laptop's interpreter. Skip both local checks if Python is unavailable. Docker pulls missing images, starts each interpreter and prints its version. The local Python version stays the same.

**Read the command** • In `docker run [options] IMAGE [command]`, options before the image tell Docker what to do. Words after the image specify the program and its arguments.

**Checkpoint** • Both containers should show Exited (0). Python completed its task. A batch scoring job can end the same way. A web server normally stays alive to accept requests.

```powershell
docker rm d01-py311 d01-py312
```




### Choose the correct expectation

A prediction script exits once it has produced a result. A worker waits for more queue messages. A training process can run for hours and still exit successfully. A server that disappears during startup needs investigation. The same Exited state has different meanings for each workload.

**What Docker can and cannot guarantee** • Packaging reduces dependency conflicts, simplifies onboarding and makes releases repeatable. The host must still provide compatible hardware, sufficient RAM and working networking. Containerization alone cannot fix model accuracy, broken credentials, GPU driver compatibility or data loss.



### Troubleshooting your first run

1. PowerShell cannot find Docker. Try `Get-Command docker`. Reopen PowerShell after installation.
2. Client works but Server fails. Check Docker Desktop, `docker context ls` and `wsl --status`.
3. Unable to find image locally. Wait for the pull to complete. If it fails, read the final registry or network error.
