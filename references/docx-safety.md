# DOCX Safety

## Editing Boundary

Determine正文 start and end headings before editing. Treat all content outside that range as immutable unless the user explicitly expands scope.

## Embedded Objects

A paragraph can contain visible text and an invisible anchor for:

- images and drawings;
- equations;
- charts;
- fields and generated content.

Assigning `paragraph.text = ...` or clearing all runs can delete those objects. Leave such paragraphs unchanged unless using precise OOXML editing.

## Required Verification

Compare source and output for:

- paragraph count;
- section count;
- inline-shape count;
- media-file count;
- text outside the approved scope;
- protected terms, citations, and numbers.

Run `scripts/validate_integrity.py` before delivery.

