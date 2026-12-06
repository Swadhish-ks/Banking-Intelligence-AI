import fitz


def extract_pdf(pdf_path):
    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text").strip()

        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    document.close()

    return pages


def create_chunks(pages, chunk_size=400, overlap=60):
    chunks = []

    for page in pages:
        words = page["text"].split()

        start = 0

        while start < len(words):
            end = min(start + chunk_size, len(words))

            chunks.append({
                "text": " ".join(words[start:end]),
                "page": page["page"]
            })

            if end == len(words):
                break

            start = end - overlap

    return chunks