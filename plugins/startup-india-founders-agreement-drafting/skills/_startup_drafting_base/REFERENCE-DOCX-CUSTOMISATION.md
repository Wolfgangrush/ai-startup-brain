# REFERENCE-DOCX-CUSTOMISATION.md

## Customising the reference .docx template

The Drafter agent produces `.docx` files using python-docx. The formatting conventions in `FORMATTING.md` are applied programmatically.

### Base template
If the case folder contains a `template.docx` at `<case-folder>/template.docx`, the Drafter applies it as a style reference (font, margins, header/footer). Otherwise, the Drafter creates from defaults per `FORMATTING.md`.

### Custom styles (python-docx)
```
- 'Startup Title'      → 16pt Bold Centred
- 'Startup Heading 1'   → 14pt Bold Left
- 'Startup Heading 2'   → 12pt Bold Italic Left
- 'Startup Body'        → 12pt Regular Justified 1.5 spacing
- 'Startup Definition'  → 12pt Bold Term + Regular definition
- 'Startup Footnote'    → 10pt Regular Left
```

### Stamp paper watermark
The Drafter does not apply a "stamp paper" watermark. Indian stamp paper is physical; the .docx is the text that will be printed on stamp paper. The Stamp Duty Cover Note is a separate `.md` file.

### Annexures
Annexures are appended after the Execution Block. Each starts on a new page. Annexure markers in the body text use the format `[Annexure A]`, `[Annexure B]`.
