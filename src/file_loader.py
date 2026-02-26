import os
import pdfplumber


def extract_text_from_pdf(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text


def load_resumes(resume_folder):

    resume_texts = []
    resume_names = []

    for file in os.listdir(resume_folder):
        path = os.path.join(resume_folder, file)

        if file.endswith(".txt"):
            with open(path, "r", encoding="utf-8") as f:
                resume_texts.append(f.read())
                resume_names.append(file)

        elif file.endswith(".pdf"):
            text = extract_text_from_pdf(path)
            resume_texts.append(text)
            resume_names.append(file)

    return resume_names, resume_texts