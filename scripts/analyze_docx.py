from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from docx_common import body_indexes, has_object, load, protected_tokens


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Analyze a DOCX before academic prose revision.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--body-start", required=True)
    parser.add_argument("--body-end", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    document = load(args.input)
    indexes = body_indexes(document, args.body_start, args.body_end)
    object_indexes = [index for index in indexes if has_object(document.paragraphs[index])]
    terms = Counter()
    paragraphs = []
    for index in indexes:
        text = document.paragraphs[index].text.strip()
        tokens = protected_tokens(text)
        terms.update(tokens)
        paragraphs.append(
            {
                "index": index,
                "style": document.paragraphs[index].style.name,
                "text": text,
                "protected_tokens": tokens,
                "has_embedded_object": index in object_indexes,
            }
        )
    report = {
        "input": str(args.input),
        "paragraph_count": len(document.paragraphs),
        "body_paragraph_indexes": indexes,
        "embedded_object_paragraph_indexes": object_indexes,
        "protected_terms": sorted(terms),
        "paragraphs": paragraphs,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
