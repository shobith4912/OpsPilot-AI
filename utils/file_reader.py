from pypdf import PdfReader
from docx import Document


def extract_text(uploaded_file):
    """
    Extract text from TXT, PDF, or DOCX files.
    """

    file_type = uploaded_file.type

    # -----------------------------
    # TXT
    # -----------------------------
    if file_type == "text/plain":

        return uploaded_file.read().decode("utf-8")

    # -----------------------------
    # PDF
    # -----------------------------
    elif file_type == "application/pdf":

        reader = PdfReader(uploaded_file)

        text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    # -----------------------------
    # DOCX
    # -----------------------------
    elif file_type == (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ):

        document = Document(uploaded_file)

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        return text

    # -----------------------------
    # Unsupported
    # -----------------------------
    else:

        raise ValueError(
            "Unsupported file format."
        )