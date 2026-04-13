"""Parse FinanceBench PDF filings into Docling JSON format.

Produces one JSON file per PDF containing the full structured document
(headings, tables, text) that can be loaded back via DoclingDocument.load_from_json().

Usage:
    python parse_pdfs.py
    python parse_pdfs.py --pdf-dir pdfs --output-dir docs
"""

import argparse
import os

from docling.datamodel.base_models import InputFormat
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions


def create_converter():
    pipeline_options = PdfPipelineOptions(
        do_table_structure=True,
        do_ocr=False,
        generate_picture_images=False,
    )
    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )


def parse_filing(converter, pdf_path: str, output_dir: str) -> str:
    """Parse a single PDF and save as Docling JSON. Returns output path."""
    pdf_name = os.path.basename(pdf_path)
    json_name = pdf_name.replace(".pdf", ".json")
    output_path = os.path.join(output_dir, json_name)

    doc = converter.convert(pdf_path).document
    doc.save_to_json(output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Parse FinanceBench PDFs with Docling")
    parser.add_argument("--pdf-dir", default="pdfs", help="Directory with PDF filings")
    parser.add_argument("--output-dir", default="docs", help="Output directory for JSON files")
    args = parser.parse_args()

    pdf_dir = args.pdf_dir
    output_dir = args.output_dir

    if not os.path.isdir(pdf_dir):
        print(f"PDF directory not found: {pdf_dir}")
        return

    os.makedirs(output_dir, exist_ok=True)

    all_pdfs = sorted(f for f in os.listdir(pdf_dir) if f.endswith(".pdf"))
    already_done = {
        f.replace(".json", ".pdf")
        for f in os.listdir(output_dir)
        if f.endswith(".json")
    }

    remaining = [f for f in all_pdfs if f not in already_done]
    print(f"Total PDFs: {len(all_pdfs)}")
    print(f"Already parsed: {len(already_done)}")
    print(f"Remaining: {len(remaining)}")

    if not remaining:
        print("All PDFs already parsed")
        return

    converter = create_converter()
    failed = []

    for i, pdf_name in enumerate(remaining, 1):
        pdf_path = os.path.join(pdf_dir, pdf_name)
        print(f"\n[{i}/{len(remaining)}] {pdf_name}")
        try:
            output_path = parse_filing(converter, pdf_path, output_dir)
            print(f"  Saved to {output_path}")
        except Exception as e:
            print(f"  FAILED: {e}")
            failed.append(pdf_name)
            partial = os.path.join(output_dir, pdf_name.replace(".pdf", ".json"))
            if os.path.exists(partial):
                os.remove(partial)

    done = len(all_pdfs) - len(remaining) + (len(remaining) - len(failed))
    print(f"\nDone: {done}/{len(all_pdfs)} parsed")
    if failed:
        print(f"Failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
