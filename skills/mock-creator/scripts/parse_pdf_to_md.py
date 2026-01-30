import os
import sys

from pypdf import PdfReader


# Extracts text from a PDF and writes a simple Markdown file with page sections.


def extract_page_text(page):
    text = page.extract_text()
    return text.strip() if text else ""


def write_markdown(pdf_path: str, md_path: str):
    reader = PdfReader(pdf_path)
    base_name = os.path.basename(pdf_path)
    title = base_name
    if reader.metadata and reader.metadata.title:
        title = reader.metadata.title

    with open(md_path, "w", encoding="utf-8") as handle:
        handle.write(f"# {title}\n\n")
        handle.write(f"_Source: `{base_name}`_\n\n")
        for page_index, page in enumerate(reader.pages, start=1):
            handle.write(f"## Page {page_index}\n\n")
            text = extract_page_text(page)
            if text:
                handle.write(text)
            else:
                handle.write("_[No text extracted]_")
            handle.write("\n\n")

    print(f"Wrote {len(reader.pages)} pages to {md_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: parse_pdf_to_md.py [input pdf] [output md]")
        sys.exit(1)
    write_markdown(sys.argv[1], sys.argv[2])
