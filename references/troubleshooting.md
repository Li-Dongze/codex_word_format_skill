# Troubleshooting

## TOC still shows Chinese numerals
Fix the legacy heading projection in `src/scene/manager.py`. The thesis body may already be correct while the TOC still reads from the old legacy view.

## Headings are numbered twice
Disable the `heading_numbering` pipeline step when the source text already contains chapter/section numbers.

## Word field refresh times out
Kill any lingering `WINWORD` processes and retry with a longer timeout.

## TOC picked up the cover title
Keep the cover title as a normal paragraph and make sure TOC generation only scans real heading paragraphs.

## Body and TOC styles disagree
Check both layers:
- `build_thesis_word_headless.py` for source text and paragraph styles
- `src/scene/manager.py` for numbering projection

## Leading 0 in header
If a chapter header shows a leading `0`, the header template is still rendering the `STYLEREF ... \n` number field. Remove that number field and keep only the title `STYLEREF` field for body sections.
