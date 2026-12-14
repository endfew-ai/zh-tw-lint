#!/usr/bin/env python3
"""檢查繁體中文文件裡的中國大陸用語，建議改成台灣常用說法。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

TERMS_PATH = Path(__file__).with_name("terms.json")
TEXT_SUFFIXES = {".md", ".txt", ".rst"}


def load_terms(path: Path = TERMS_PATH) -> dict[str, str]:
    with path.open(encoding="utf-8") as f:
        terms = json.load(f)
    return dict(sorted(terms.items(), key=lambda item: -len(item[0])))


def check_text(text: str, terms: dict[str, str], ignore: set[str] | None = None) -> list[tuple[int, str, str]]:
    ignore = ignore or set()
    findings: list[tuple[int, str, str]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        hits = [
            (line.index(term), term, suggestion)
            for term, suggestion in terms.items()
            if term in line and term not in ignore
        ]
        for _, term, suggestion in sorted(hits):
            findings.append((line_number, term, suggestion))
    return findings


def fix_text(text: str, terms: dict[str, str], ignore: set[str] | None = None) -> str:
    ignore = ignore or set()
    for term, suggestion in terms.items():
        if term not in ignore:
            text = text.replace(term, suggestion)
    return text


def load_ignore(path: str | None) -> set[str]:
    if not path:
        return set()
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {line.strip() for line in lines if line.strip() and not line.strip().startswith("#")}


def iter_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        path = Path(raw)
        if path.is_dir():
            files.extend(sorted(p for p in path.rglob("*") if p.suffix in TEXT_SUFFIXES))
        elif path.is_file():
            files.append(path)
        else:
            print(f"找不到檔案: {raw}", file=sys.stderr)
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="zh-tw-lint", description="檢查繁體中文文件裡的中國大陸用語，建議改成台灣常用說法。")
    parser.add_argument("paths", nargs="+", help="要檢查的檔案或資料夾")
    parser.add_argument("--fix", action="store_true", help="直接把找到的詞彙改成台灣常用說法")
    parser.add_argument("--ignore-file", help="忽略清單檔案，一行一個詞，# 開頭為註解")
    args = parser.parse_args(argv)

    terms = load_terms()
    ignore = load_ignore(args.ignore_file)
    found = False
    for path in iter_files(args.paths):
        text = path.read_text(encoding="utf-8", errors="ignore")
        findings = check_text(text, terms, ignore)
        for line_number, term, suggestion in findings:
            print(f"{path}:{line_number}: {term} -> {suggestion}")
            found = True
        if args.fix and findings:
            path.write_text(fix_text(text, terms, ignore), encoding="utf-8")
            print(f"{path}: 已自動修正 {len(findings)} 處")
    return 0 if args.fix else (1 if found else 0)


if __name__ == "__main__":
    raise SystemExit(main())
