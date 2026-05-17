---
name: thesis-word-format
description: Automate thesis DOCX formatting, headless export, TOC refresh, heading-numbering fixes, and final verification for thesis workspaces that use Lark-Formatter-main. Use when a user asks to export or repair a thesis Word file, adjust margins/headings/TOC/page numbers, or replace GUI formatting with a scripted Word pipeline.
---

# Thesis Word Format

## Overview
Use the headless thesis pipeline, not the GUI. Treat the school guide as the source of truth, keep the thesis workspace layout intact, and verify the final DOCX after Word field refresh.

## Workflow
1. Find the thesis root and read the guidebook or local format rules first.
2. Rebuild the intermediate DOCX from chapter/source text.
3. Run `Lark-Formatter-main` headlessly.
4. Refresh Word fields in a real Word instance.
5. Verify the final DOCX text and styles, then change only the smallest layer that is wrong.

## Formatting Rules
- Prefer `scripts/build_thesis_word_headless.py` over any GUI tool.
- Keep page setup stable: A4, `2.5 / 2.1 / 2.1 / 2.1 cm` margins, `0.5 cm` gutter, `1.5 cm` header/footer distance.
- Keep the cover title as a normal paragraph so it does not leak into the TOC.
- Preserve thesis numbering as `第1章`, `1.1`, `1.1.1`.
- If body headings already contain numbers, disable the `heading_numbering` pipeline step to avoid duplicate numbering.
- If TOC shows Chinese numerals while the body is Arabic, fix the legacy projection in `src/scene/manager.py` so `heading1` uses Arabic numbering with `第{current}章`, and `heading2`/`heading3` use dotted Arabic templates.
- If a stray `0` appears before the chapter title in the header, remove the `STYLEREF ... \n` number field and keep only the title `STYLEREF` field.

## Automation
- Use `scripts/run_thesis_word_flow.py` when the workspace matches the thesis layout.
- If Word field refresh hangs, kill lingering `WINWORD` processes and retry with a longer timeout.
- Verify the result by reading DOCX paragraphs and styles, not by trusting the export log alone.

## References
- `references/workflow.md`
- `references/troubleshooting.md`
