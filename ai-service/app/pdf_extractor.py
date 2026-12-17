
from pathlib import Path

from pypdf import PdfReader


def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        extracted_text += page_text + "\n"

        print(f"Processed page: {page_number}")

    return extracted_text


if __name__ == "__main__":
    pdf_path = Path(__file__).resolve().parents[2] / "documents" / "sample.pdf"

    text = extract_text_from_pdf(pdf_path)

    print("\n----- EXTRACTED DOCUMENT TEXT -----\n")
    print(text)



from pypdf import PdfReader


def extract_pages_from_pdf(file_path):
    reader = PdfReader(file_path)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""

        pages.append({
            "page_number": page_number,
            "text": page_text
        })

        print(f"Processed page: {page_number}")

    return pages




