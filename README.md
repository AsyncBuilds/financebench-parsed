# FinanceBench Parsed Documents

Pre-parsed [FinanceBench](https://github.com/patronus-ai/financebench) SEC filings (10-K, 10-Q, 8-K) in [Docling](https://github.com/DS4SD/docling) JSON format.

**366 documents** from 43 companies, covering filings from 2014-2023.

Saves you hours of PDF parsing, just load and use.

## Quick Start

```bash
pip install docling-core
```

```python
from docling_core.types.doc import DoclingDocument

doc = DoclingDocument.load_from_json("docs/3M_2022_10K.json")

for item, level in doc.iterate_items():
    print(item.text[:100] if hasattr(item, 'text') else type(item).__name__)
```

See [load_example.py](load_example.py) for a more complete example.

## What's Included

```
docs/                   # 366 Docling JSON files
  3M_2015_10K.json
  3M_2018_10K.json
  3M_2022_10K.json
  3M_2023Q2_10Q.json
  ADOBE_2015_10K.json
  ADOBE_2016_10K.json
  ...
parse_pdfs.py           # Script used to generate these files
load_example.py         # Example: load and inspect a document
```

Each JSON file contains the full structured document with:
- **Section headings** with hierarchy levels
- **Tables** with row/column structure (exportable to markdown)
- **Text blocks** with reading order preserved
- **Page-level metadata**

## Parsing Details

Parsed with Docling using these settings:
- `do_table_structure=True` - full table cell extraction
- `do_ocr=False` - SEC filings are native PDF, no OCR needed
- `generate_picture_images=False` - images skipped (tables/text contain the data)

To re-parse from the original PDFs:
```bash
pip install docling
# Download PDFs from https://github.com/patronus-ai/financebench/tree/main/pdfs
python parse_pdfs.py --pdf-dir pdfs --output-dir docs
```

## Source

The original PDF filings are SEC public filings from the [FinanceBench](https://github.com/patronus-ai/financebench) dataset. If you use this data, please cite the FinanceBench paper:

```bibtex
@misc{islam2023financebench,
    title={FinanceBench: A New Benchmark for Financial Question Answering},
    author={Pranab Islam and Anand Kannappan and Douwe Kiela and Rebecca Qian and Nino Scherrer and Bertie Vidgen},
    year={2023},
    eprint={2311.11944},
    archivePrefix={arXiv},
    primaryClass={cs.CL}
}
```
