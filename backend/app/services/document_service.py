
import fitz


def extract_text_from_pdf(file_content: bytes) -> list[dict]:

    document = fitz.open(
        stream=file_content,
        filetype="pdf"
    )

    pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "page_number": page_number,
                    "text": text
                })

    finally:
        document.close()

    return pages


def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be non-negative and smaller than chunk_size"
        )

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        start = end - overlap

    return chunks


def process_pdf(file_content: bytes) -> dict:

    pages = extract_text_from_pdf(file_content)

    all_chunks = []

    for page in pages:

        page_chunks = chunk_text(page["text"])

        for index, chunk in enumerate(page_chunks):

            all_chunks.append({
                "page_number": page["page_number"],
                "chunk_index": index,
                "text": chunk
            })

    return {
        "total_pages": len(pages),
        "extracted_characters": sum(
            len(page["text"]) for page in pages
        ),
        "chunks": all_chunks
    }
