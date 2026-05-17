from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def _resolve_paths(project_root: Path) -> tuple[Path, Path]:
    candidates = [
        project_root / "偏算法版",
        project_root,
    ]
    for base in candidates:
        build_script = base / "scripts" / "build_thesis_word_headless.py"
        if build_script.exists():
            return base, build_script
    raise FileNotFoundError("Could not find build_thesis_word_headless.py")


def _default_output(project_root: Path) -> Path:
    candidate = project_root / "偏算法版" / "final_thesis_word.docx"
    if candidate.parent.exists():
        return candidate
    return project_root / "final_thesis_word.docx"


def _preview_docx(docx_path: Path, limit: int) -> None:
    from docx import Document

    doc = Document(str(docx_path))
    shown = 0
    for idx, para in enumerate(doc.paragraphs):
        text = (para.text or "").strip()
        if not text:
            continue
        style = para.style.name if para.style else None
        print(f"{idx:03d} | {style} | {text}")
        shown += 1
        if shown >= limit:
            break


def main() -> int:
    parser = argparse.ArgumentParser(description="Run thesis DOCX export, field refresh, and preview")
    parser.add_argument("--project-root", type=Path, required=True, help="Thesis workspace root")
    parser.add_argument("--output", type=Path, default=None, help="Final DOCX path")
    parser.add_argument("--refresh-timeout", type=int, default=60, help="Word field refresh timeout in seconds")
    parser.add_argument("--skip-refresh", action="store_true", help="Skip Word field refresh")
    parser.add_argument("--preview", type=int, default=20, help="Number of non-empty paragraphs to print")
    args = parser.parse_args()

    project_root = args.project_root.resolve()
    base_dir, build_script = _resolve_paths(project_root)
    lark_main = base_dir / "Lark-Formatter-main"
    output = (args.output or _default_output(project_root)).resolve()

    build_cmd = [
        sys.executable,
        "-X",
        "utf8",
        str(build_script),
        "--rebuild-intermediate",
        "--output",
        str(output),
    ]
    subprocess.run(build_cmd, cwd=str(base_dir), check=True)

    if not args.skip_refresh:
        sys.path.insert(0, str(lark_main))
        from src.docx_io.field_refresh import refresh_doc_fields_with_word

        ok, detail = refresh_doc_fields_with_word(str(output), timeout_sec=args.refresh_timeout)
        print(detail)
        if not ok:
            raise RuntimeError(detail)

    _preview_docx(output, max(args.preview, 0))
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
