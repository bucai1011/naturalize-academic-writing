---
name: naturalize-academic-writing
description: Use when revising Chinese academic writing, theses, course papers, technical reports, DOCX files, or plain text that reads mechanically, repetitively, or overly templated while facts, terminology, citations, numbers, and document structure must remain intact.
---

# Naturalize Academic Writing

## Overview

Revise academic prose so it reads like careful human-authored writing. Improve clarity and rhythm without promising any detector score or targeting a specific detector.

## Core Rules

- Preserve every fact, claim, conclusion, citation marker, number, command, path, API name, and technical term.
- Edit only the user-approved scope. For DOCX files, default to正文 and leave封面、摘要、目录、致谢、参考文献 unchanged.
- Never replace the text of a paragraph containing an embedded image, drawing, equation, field, or object.
- Do not use mechanical synonym substitution across the whole document.
- Do not add deliberate grammar errors, fake personal experience, fabricated evidence, or unsupported claims.
- Treat detector scores as unstable signals, not a success guarantee.

## Workflow

1. Identify the requested scope and input type.
2. For DOCX, run `scripts/analyze_docx.py` before editing:

```powershell
python scripts/analyze_docx.py input.docx --body-start "1 正文" --body-end "致 谢" --output analysis.json
```

3. Read `references/rewriting-strategies.md`. Choose a strategy per paragraph:
   - High terminology density: shorten or split while preserving every protected token.
   - Low terminology density: add concrete explanation only when already supported by the source.
   - Repetitive short sentences: vary structure and rhythm.
   - Already natural prose: make minimal or no changes.
4. Preserve paragraph order, numbering, headings, captions, lists, and code-like content.
5. Save to a new file. Never overwrite the source unless explicitly requested.
6. Run `scripts/validate_integrity.py` after editing:

```powershell
python scripts/validate_integrity.py input.docx output.docx --body-start "1 正文" --body-end "致 谢" --output integrity.json
```

7. If validation fails, repair the output and rerun validation. Do not deliver a failing document.

## Paragraph Decisions

| Situation | Preferred action |
|---|---|
| Many technical terms, commands, citations, or numbers | Compress surrounding prose; keep protected tokens exact |
| Few protected terms and dense abstract prose | Expand supported reasoning slightly; use concrete phrasing |
| Repeated “通过、实现、能够、提高、主要” patterns | Rebuild the sentence rather than swapping one word |
| Short test-result statements | State the observation plainly; avoid identical conclusion templates |
| Paragraph contains an embedded object | Leave the paragraph untouched |
| Original is already natural and accurate | Keep it |

## Delivery

Report:

- output path;
- edited scope and changed paragraph count;
- integrity validation result;
- any content intentionally left unchanged for safety.

Do not claim that the revision will pass or reach a particular AIGC-detection percentage.

