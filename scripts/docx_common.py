from __future__ import annotations

import re
import zipfile
from pathlib import Path

from docx import Document


OBJECT_MARKERS = ("<w:drawing", "<w:pict", "<w:object", "<m:oMath", "<w:fldChar")
TOKEN_RE = re.compile(
    r"\[\d+\]|\d+(?:\.\d+)?(?:ms)?|"
    r"[A-Z][A-Za-z0-9_.+/*:-]*(?: [A-Z][A-Za-z0-9_.+/*:-]*)+|"
    r"[A-Za-z][A-Za-z0-9_.+/*:-]*"
)


def load(path: Path):
    return Document(str(path))


def has_object(paragraph) -> bool:
    xml = paragraph._p.xml
    return any(marker in xml for marker in OBJECT_MARKERS)


def body_indexes(document, start: str, end: str) -> list[int]:
    active = False
    indexes: list[int] = []
    found_start = False
    for index, paragraph in enumerate(document.paragraphs):
        text = paragraph.text.strip()
        if text == start:
            active = True
            found_start = True
            continue
        if active and text == end:
            break
        if active:
            indexes.append(index)
    if not found_start:
        raise ValueError(f"Body start heading not found: {start}")
    return indexes


def protected_tokens(text: str) -> list[str]:
    return TOKEN_RE.findall(text)


def media_count(path: Path) -> int:
    with zipfile.ZipFile(path) as package:
        return sum(name.startswith("word/media/") for name in package.namelist())
