# 1.3 · Problems before Docker

> Related saved notes · original text incomplete. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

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

**Full saved reading** · [Lesson 01 · Why Docker exists](../../references/saved-course/lessons/01.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-02-why-docker-is-needed/README.md) · [Next lesson](../lesson-04-virtual-machines-vs-containers/README.md)
