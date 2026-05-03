# Python-PDFtoPNG

Converts PDF files into PNG images — one image per page.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Drop one or more PDF files into the `input/` folder
2. Run the script:

```bash
python main.py
```

3. PNG files will appear in `output/`, named `<filename>_page_001.png`, `<filename>_page_002.png`, etc.

> The `output/` folder is automatically cleared on each run.

## Notes

- Multi-page PDFs are fully supported — every page is exported
- Corrupted or password-protected PDFs are skipped with a warning
- Uses [PyMuPDF](https://pymupdf.readthedocs.io/) — no external binaries required
