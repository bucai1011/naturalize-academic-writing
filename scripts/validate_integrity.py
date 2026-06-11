from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from docx_common import body_indexes, load, media_count, protected_tokens


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Validate DOCX integrity after academic prose revision.")
    parser.add_argument("source", type=Path)
    parser.add_argument("output_docx", type=Path)
    parser.add_argument("--body-start", required=True)
    parser.add_argument("--body-end", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    source = load(args.source)
    output = load(args.output_docx)
    source_body = set(body_indexes(source, args.body_start, args.body_end))
    output_body = set(body_indexes(output, args.body_start, args.body_end))

    common_count = min(len(source.paragraphs), len(output.paragraphs))
    outside_changes = [
        index
        for index in range(common_count)
        if index not in source_body and source.paragraphs[index].text != output.paragraphs[index].text
    ]
    source_tokens = Counter(
        token
        for index in source_body
        for token in protected_tokens(source.paragraphs[index].text)
    )
    output_tokens = Counter(
        token
        for index in output_body
        for token in protected_tokens(output.paragraphs[index].text)
    )
    lost = sorted(token for token, count in source_tokens.items() if output_tokens[token] < count)

    report = {
        "source": str(args.source),
        "output": str(args.output_docx),
        "paragraph_count_preserved": len(source.paragraphs) == len(output.paragraphs),
        "section_count_preserved": len(source.sections) == len(output.sections),
        "inline_shapes_preserved": len(source.inline_shapes) == len(output.inline_shapes),
        "media_files_preserved": media_count(args.source) == media_count(args.output_docx),
        "body_boundaries_preserved": source_body == output_body,
        "outside_body_changed_indexes": outside_changes,
        "lost_protected_tokens": lost,
    }
    report["valid"] = all(
        [
            report["paragraph_count_preserved"],
            report["section_count_preserved"],
            report["inline_shapes_preserved"],
            report["media_files_preserved"],
            report["body_boundaries_preserved"],
            not outside_changes,
            not lost,
        ]
    )
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload)
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
