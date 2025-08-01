import pdfplumber

def extract_text_from_pdf(path: str) -> str:
    """
    Extracts text from all pages of a PDF.

    Args:
        path (str): Path to the PDF file.

    Returns:
        str: Concatenated text from all pages.
    """
    try:
        with pdfplumber.open(path) as pdf:
            return "\n".join([
                page.extract_text() or "" for page in pdf.pages
            ])
    except Exception as e:
        return f"Error reading PDF: {str(e)}"
