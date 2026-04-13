"""Example: load a parsed FinanceBench document and inspect its structure."""

from docling_core.types.doc import DoclingDocument

# Load a parsed document
doc = DoclingDocument.load_from_json("docs/3M_2022_10K.json")

# Print basic info
print(f"Source: {doc.origin.filename}")
print(f"Pages: {doc.pages}")
print()

# Walk the document structure
section_count = 0
table_count = 0
text_count = 0

for item, level in doc.iterate_items():
    from docling_core.types.doc import SectionHeaderItem, TableItem, TextItem

    if isinstance(item, SectionHeaderItem):
        section_count += 1
        # Print first 10 headings as a preview
        if section_count <= 10:
            indent = "  " * level
            print(f"{indent}{item.text}")

    elif isinstance(item, TableItem):
        table_count += 1

    elif isinstance(item, TextItem):
        text_count += 1

print(f"\n... ({section_count} headings total)")
print(f"\nDocument contains:")
print(f"  {section_count} section headings")
print(f"  {table_count} tables")
print(f"  {text_count} text blocks")

# Export a table as markdown
print("\n--- First table (markdown) ---")
for item, level in doc.iterate_items():
    if isinstance(item, TableItem):
        print(item.export_to_markdown(doc)[:500])
        break
