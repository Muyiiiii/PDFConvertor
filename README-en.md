# PDF Convertor

A small interactive command-line tool that converts PDF files to **PNG images** (with page-range selection) or **plain text**, all from a single unified entry point.

## Features

- **Auto-discovery** &mdash; recursively scans the project root and lists every subdirectory that contains PDF files, so you can keep PDFs organized however you like.
- **Unified entry point** &mdash; one script (`main_pdf_convert.py`) routes to the right converter based on your choice.
- **PDF &rarr; PNG** with flexible page selection (`1,3,5-7`), automatic zero-padded filenames, and configurable DPI.
- **PDF &rarr; TXT** page-by-page text extraction with overwrite confirmation.
- **No personal data baked in** &mdash; all paths are resolved relative to the script location.

## Project Structure

```
PDFConvertor/
├── main_pdf_convert.py     # Unified entry point
├── function/               # Conversion modules
│   ├── __init__.py
│   ├── pdf_to_png.py       # convert(pdf_path, out_dir, dpi=200)
│   └── pdf_to_txt.py       # convert(pdf_path, out_dir)
├── pdf/                    # Drop your PDFs here (or anywhere under the project)
├── png/                    # Default PNG output directory
├── txt/                    # Default TXT output directory
├── README.md               # Chinese README
└── README-en.md            # This file
```

## Requirements

- Python **3.9+** (uses `list[Path]` style type hints)
- [PyMuPDF](https://pymupdf.readthedocs.io/) &mdash; for PDF&rarr;PNG rendering
- [pypdf](https://pypdf.readthedocs.io/) &mdash; for PDF&rarr;TXT extraction

Install both with:

```bash
pip install pymupdf pypdf
```

## Usage

1. Place one or more `.pdf` files anywhere inside the project directory (the default `pdf/` folder is recommended).
2. Run the unified entry point:

   ```bash
   python main_pdf_convert.py
   ```

3. Follow the interactive prompts:

   1. **Pick a PDF source directory** &mdash; the script scans the project root recursively and lists every directory that contains at least one PDF (auto-selected when only one exists).
   2. **Pick a PDF file** from that directory (auto-selected when only one exists).
   3. **Pick a conversion mode**: `[1] PDF -> PNG` or `[2] PDF -> TXT`.
   4. **Pick an output directory** (defaults to `./png/` or `./txt/`; press Enter to accept).
   5. *(PNG only)* **Enter a page range** &mdash; see the table below.

### Page Range Syntax (PNG mode)

| Input        | Meaning                              |
| ------------ | ------------------------------------ |
| `3`          | Page 3 only                          |
| `1,3,5`      | Pages 1, 3, and 5                    |
| `5-10`       | Pages 5 through 10 (inclusive)       |
| `1,3,5-7`    | Pages 1, 3, 5, 6, 7                  |
| *(empty)*    | All pages                            |

Page numbers outside the document's range are silently dropped, with a notice printed to the console.

## Output Details

**PNG mode**

- Filename pattern: `<pdf_stem>_p<page>.png` &mdash; e.g. `report_p03.png`.
- Page numbers are zero-padded to match the total page count for natural sort order.
- Default resolution is **200 DPI**. Adjust it by changing `DEFAULT_DPI` at the top of `function/pdf_to_png.py`, or by passing `dpi=` when calling `convert()` programmatically.

**TXT mode**

- Filename pattern: `<pdf_stem>.txt`.
- Pages are joined with a blank line between them.
- If the output file already exists, you'll be asked to confirm overwrite (default: no).

## Example Session

```text
$ python main_pdf_convert.py
=== PDF Converter ===
Scanning root: /path/to/PDFConvertor

Found 1 directory containing PDFs:
Auto-selected the only PDF-containing directory: pdf/

Found 3 PDFs in pdf/:
  [1] paper_a.pdf
  [2] paper_b.pdf
  [3] report.pdf
Choose a number (1-3): 3

Choose a conversion mode:
  [1] PDF -> PNG
  [2] PDF -> TXT
Choose a number (1-2): 1

PNG output directory [default: /path/to/PDFConvertor/png]:
Loaded report.pdf, 12 pages total.
Enter pages to export (e.g. 1,3,5-7, leave empty for all): 1,3,5-7
Saved report_p01.png
Saved report_p03.png
Saved report_p05.png
Saved report_p06.png
Saved report_p07.png
Done. Exported 5 pages to /path/to/PDFConvertor/png.
```

*(Actual prompts in the interactive session are in Chinese; this example uses English for clarity.)*

## Programmatic Use

You can also import the conversion functions directly:

```python
from pathlib import Path
from function import pdf_to_png, pdf_to_txt

pdf_to_png.convert(Path("input.pdf"), Path("out_png"), dpi=300)
pdf_to_txt.convert(Path("input.pdf"), Path("out_txt"))
```

Note that both functions are currently interactive (they prompt for page selection / overwrite confirmation). Wrap or refactor them if you need fully unattended batch processing.

## License

No license has been specified. Add one (e.g. `LICENSE` with MIT/Apache-2.0/etc.) before publishing if you want to grant explicit reuse rights.
