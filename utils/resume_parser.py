import docx2txt
from pdfminer.high_level import extract_text


def extract_text_from_pdf(file_path):
    try:
        text = extract_text(file_path)
        return text
    except:
        return ""


def extract_text_from_docx(file_path):
    try:
        text = docx2txt.process(file_path)
        return text
    except:
        return ""


def extract_resume_text(file_path):

    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)

    else:
        return "Unsupported file format"