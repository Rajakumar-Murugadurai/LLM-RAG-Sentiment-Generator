import os
from PyPDF2 import PdfReader
import re


def load_text_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def load_pdf_file(filepath):
    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def load_documents(directory):
    """Load all .txt and .pdf files from a directory."""
    docs = []
    for fname in os.listdir(directory):
        fpath = os.path.join(directory, fname)
        if fname.endswith(".txt"):
            docs.append({"source": fname, "text": load_text_file(fpath)})
        elif fname.endswith(".pdf"):
            docs.append({"source": fname, "text": load_pdf_file(fpath)})
    return docs


def chunk_by_section(text):
    """Split text by SECTION headers for better semantic chunks."""
    # Split by section headers, keeping the header with its content
    parts = re.split(r'\n(?=SECTION \d+:)', text)
    chunks = []
    for part in parts:
        part = part.strip()
        if not part or len(part) < 20:
            continue
        # Keep newlines intact for formatting later
        # If section is very long, split by sub-categories
        if len(part) > 800:
            # Try splitting by category headers (e.g., "Appetizers:", "Pasta:")
            sub_parts = re.split(r'\n(?=[A-Z][a-z]+.*:\s*\n)', part)
            if len(sub_parts) > 1:
                # Keep the section header with the first sub-part
                header_match = re.match(r'(SECTION \d+:.*?\n-+\n?)', part, re.DOTALL)
                header = header_match.group(0) if header_match else ""
                for sp in sub_parts:
                    sp = sp.strip()
                    if sp and len(sp) > 20:
                        # Add header context if not already there
                        if not sp.startswith("SECTION") and header:
                            sp = header + sp
                        chunks.append(sp)
            else:
                chunks.append(part)
        else:
            chunks.append(part)
    return chunks


def load_and_chunk(directory):
    """Load all documents and return list of chunks with metadata."""
    docs = load_documents(directory)
    all_chunks = []
    for doc in docs:
        chunks = chunk_by_section(doc["text"])
        for i, chunk in enumerate(chunks):
            all_chunks.append({"text": chunk, "source": doc["source"], "chunk_id": i})
    return all_chunks
