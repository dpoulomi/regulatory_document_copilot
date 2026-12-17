
import re
from pdf_extractor import extract_pages_from_pdf


def split_long_paragraph(paragraph, max_size):
    """Split a long paragraph without cutting words or sentences."""

    sentences = re.split(r'(?<=[.!?])\s+', paragraph)

    pieces = []
    current = ""

    for sentence in sentences:

        if len(sentence) > max_size:
            if current:
                pieces.append(current)
                current = ""

            words = sentence.split()

            for word in words:
                if len(word) > max_size:
                    if current:
                        pieces.append(current)
                        current = ""

                    pieces.append(word)
                    continue

                if len(current) + len(word) + 1 <= max_size:
                    current = f"{current} {word}".strip()
                else:
                    if current:
                        pieces.append(current)
                    current = word

        elif len(current) + len(sentence) + 1 <= max_size:
            current = f"{current} {sentence}".strip()

        else:
            if current:
                pieces.append(current)
            current = sentence

    if current:
        pieces.append(current)

    return pieces


def chunk_pages(pages, chunk_size=1000, overlap=150):

    chunks = []

    for page in pages:

        page_number = page["page_number"]
        text = page["text"].strip()

        if not text:
            continue

        # Split text into paragraphs using blank lines
        paragraphs = [
            p.strip()
            for p in re.split(r'\n\s*\n', text)
            if p.strip()
        ]

        # Handle PDFs where long paragraphs exceed chunk size
        paragraphs_to_process = []

        for paragraph in paragraphs:
            if len(paragraph) > chunk_size:
                paragraphs_to_process.extend(
                    split_long_paragraph(paragraph, chunk_size)
                )
            else:
                paragraphs_to_process.append(paragraph)

        current_chunk = ""

        for paragraph in paragraphs_to_process:

            candidate = f"{current_chunk}\n\n{paragraph}".strip()

            if len(candidate) <= chunk_size:
                current_chunk = candidate

            else:
                if current_chunk:
                    chunks.append({
                        "chunk_id": len(chunks) + 1,
                        "page_number": page_number,
                        "text": current_chunk
                    })

                # Carry the previous paragraph's tail as overlap
                previous_tail = (
                    current_chunk[-overlap:]
                    if current_chunk else ""
                )

                current_chunk = f"{previous_tail} {paragraph}".strip()

        if current_chunk:
            chunks.append({
                "chunk_id": len(chunks) + 1,
                "page_number": page_number,
                "text": current_chunk
            })

    return chunks


if __name__ == "__main__":

    pdf_path = "documents/sample.pdf"

    # Step 1: Extract PDF page by page
    pages = extract_pages_from_pdf(pdf_path)

    # Step 2: Create meaningful chunks
    chunks = chunk_pages(
        pages,
        chunk_size=1000,
        overlap=150
    )

    # Step 3: Display results
    print("\nTotal chunks created:", len(chunks))

    for chunk in chunks[:5]:
        print(f"\n--- CHUNK {chunk['chunk_id']} ---")
        print("Page:", chunk["page_number"])
        print(chunk["text"])
