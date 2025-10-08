import PyPDF2

def extract_resume_text(resume_file):
    pdf_reader = PyPDF2.PdfReader(resume_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text
