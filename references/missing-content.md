# Source limitations

No complete verbatim chat transcript is bundled. Phases 1–8 rely on saved notes and retrieved headings. Phase 10 has an outline. The earlier notes use a different order. Phases 9, 11 and 12 include selected chat explanations, examples and code, with edits to formatting and some additional lab instructions. Some original prose, diagrams, snippets, interview answers and exchanges are absent. The full chat export is needed for a lossless archive.

Phases 13 and 14 are outlines with related reading, not completed lessons. No original image files were recovered. No downloadable image names could be established. Mermaid appears inline in the book and selected lesson pages. Nested images folders are reserved for verified source assets. Real credentials do not belong here.

## Optional recovery from an existing ChatGPT JSON export

Keep the original export outside the repository. This optional helper reads the common conversations.json mapping format locally. It lists matching titles, then extracts user and assistant text from the selected active branch into private-transcript, which is ignored by Git. Only run on your own trusted file. Never commit the raw export. The helper does not redact keys, import images, capture alternate branches or assign messages to lessons. Inspect each message and redact sensitive text before adding it to a lesson. Use a fresh output folder on a second run.

```powershell
python references/import-chat.py "D:\exports\conversations.json"
python references/import-chat.py "D:\exports\conversations.json" YOUR_CONVERSATION_ID
```
