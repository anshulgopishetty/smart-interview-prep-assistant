# core/resume_parser.py
# Handles extracting raw text from uploaded resume files.
# Supports PDF (via pdfplumber) and plain .txt files.

import io
import pdfplumber
from utils.helpers import clean_text


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract all text from a PDF file given its raw bytes.

    pdfplumber is more reliable than PyPDF2 for real-world resumes
    because it handles multi-column layouts and tables better.

    Args:
        file_bytes: raw bytes of the uploaded PDF file

    Returns:
        A single string with all text from all pages.
        Returns an empty string if extraction fails.
    """
    extracted_pages = []

    try:
        # Wrap bytes in a file-like object so pdfplumber can read it
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page_number, page in enumerate(pdf.pages, start=1):
                page_text = page.extract_text()
                if page_text:
                    extracted_pages.append(page_text)

    except Exception as e:
        # Return empty string on failure; the component layer will show an error
        print(f"[resume_parser] PDF extraction error on page: {e}")
        return ""

    # Join all pages with a newline between them
    full_text = "\n".join(extracted_pages)
    return clean_text(full_text)


def extract_text_from_txt(file_bytes: bytes) -> str:
    """
    Decode a plain .txt file from bytes to a string.

    Args:
        file_bytes: raw bytes of the uploaded text file

    Returns:
        Cleaned string content of the file.
    """
    try:
        # Try UTF-8 first, fall back to latin-1 which handles most encodings
        try:
            text = file_bytes.decode("utf-8")
        except UnicodeDecodeError:
            text = file_bytes.decode("latin-1")
        return clean_text(text)
    except Exception as e:
        print(f"[resume_parser] TXT extraction error: {e}")
        return ""


def parse_resume(uploaded_file) -> dict:
    """
    Main entry point for resume parsing.
    Takes a Streamlit UploadedFile object and returns a result dict.

    Args:
        uploaded_file: streamlit.runtime.uploaded_file_manager.UploadedFile

    Returns:
        {
            "success": bool,
            "text": str,          # full extracted text
            "file_name": str,
            "file_type": str,     # "pdf" or "txt"
            "char_count": int,
            "word_count": int,
            "error": str          # only set if success=False
        }
    """
    if uploaded_file is None:
        return {"success": False, "text": "", "error": "No file provided."}

    file_bytes = uploaded_file.read()
    file_name  = uploaded_file.name.lower()

    # Determine file type
    if file_name.endswith(".pdf"):
        file_type = "pdf"
        text      = extract_text_from_pdf(file_bytes)
    elif file_name.endswith(".txt"):
        file_type = "txt"
        text      = extract_text_from_txt(file_bytes)
    else:
        return {
            "success": False,
            "text": "",
            "error": f"Unsupported file type. Please upload a .pdf or .txt file.",
        }

    if not text or len(text.strip()) < 50:
        return {
            "success": False,
            "text": text,
            "error": (
                "Could not extract enough text from the file. "
                "If this is a scanned PDF (image-based), text extraction won't work. "
                "Try copying your resume into a .txt file instead."
            ),
        }

    return {
        "success":    True,
        "text":       text,
        "file_name":  uploaded_file.name,
        "file_type":  file_type,
        "char_count": len(text),
        "word_count": len(text.split()),
        "error":      "",
    }
