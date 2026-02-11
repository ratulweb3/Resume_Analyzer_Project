import pdfplumber
import docx2txt

def extract_text(file):
    if file.name.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text()
        return text

    elif file.name.endswith(".docx"):
        return docx2txt.process(file)

    else:
        return ""
