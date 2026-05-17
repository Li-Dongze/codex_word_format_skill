# Workflow

Use this sequence when editing a thesis DOCX:

1. Locate the thesis workspace.
2. Read the guidebook and note the required page setup, chapter numbering, abstract rules, TOC rules, and reference layout.
3. Edit the source chain first:
   - `偏算法版/scripts/build_thesis_word_headless.py`
   - `偏算法版/Lark-Formatter-main/src/scene/manager.py`
4. Rebuild the intermediate DOCX.
5. Run the formatter pipeline headlessly.
6. Refresh Word fields in Word/COM.
7. Inspect the resulting DOCX paragraphs and styles.

Typical commands:

```powershell
python -X utf8 PATH_TO_THESIS_WORKSPACE\偏算法版\scripts\build_thesis_word_headless.py --rebuild-intermediate --output PATH_TO_THESIS_WORKSPACE\偏算法版\final_thesis_word.docx
python -X utf8 PATH_TO_SKILL_REPO\scripts\run_thesis_word_flow.py --project-root PATH_TO_THESIS_WORKSPACE --output PATH_TO_THESIS_WORKSPACE\偏算法版\final_thesis_word.docx
```

Quick validation:

```powershell
python -X utf8 -c "from docx import Document; doc=Document(r'PATH_TO_THESIS_WORKSPACE\偏算法版\final_thesis_word.docx'); print(len(doc.paragraphs)); print(doc.paragraphs[17].text)"
```
