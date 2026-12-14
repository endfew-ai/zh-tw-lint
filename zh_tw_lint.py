#!/usr/bin/env python3
"""檢查繁體中文文件裡的中國大陸用語，建議改成台灣常用說法。"""

from __future__ import annotations

import json
import sys
from pathlib import Path

TERMS_PATH = Path(__file__).with_name("terms.json")
TEXT_SUFFIXES = {".md", ".txt", ".rst"}


def load_terms(path: Path = TERMS_PATH) -> dict[str, str]:
    with path.open(encoding="utf-8") as f:
        terms = json.load(f)
    # 先比對較長的詞，避免「視頻會議」被「視頻」先攔截。
    return dict(sorted(terms.items(), key=lambda item: -len(item[0])))


def check_text(text: str, terms: dict[str, str]) -> list[tuple[int, str, str]]:
    findings: list[tuple[int, str, str]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        hits = [
            (line.index(term), term, suggestion)
            for term, suggestion in terms.items()
            if term in line
        ]
        for _, term, suggestion in sorted(hits):
            findings.append((line_number, term, suggestion))
    return findings


def iter_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        path = Path(raw)
        if path.is_dir():
            files.extend(
                sorted(p for p in path.rglob("*") if p.suffix in TEXT_SUFFIXES)
            )
        elif path.is_file():
            files.append(path)
        else:
            print(f"找不到檔案: {raw}", file=sys.stderr)
    return files


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("使用方式: python3 zh_tw_lint.py <檔案或資料夾> [...]", file=sys.stderr)
        return 2

    terms = load_terms()
    found = False
    for path in iter_files(args):
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line_number, term, suggestion in check_text(text, terms):
            print(f"{path}:{line_number}: {term} -> {suggestion}")
            found = True
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
