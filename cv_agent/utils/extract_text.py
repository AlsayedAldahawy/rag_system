import fitz


def extract_text_from_pdf(path):
    text = ""
    doc = fitz.open(path)
    for page in doc:
        text += page.get_text()
    return text


def extract_text_from_txt(path):
    return open(path, "r", encoding="utf-8", errors="ignore").read()


def extract_text_from_md(path):
    return open(path, "r", encoding="utf-8", errors="ignore").read()


def extract_text(file_path, file_ext):
    if file_ext == ".pdf":
        return extract_text_from_pdf(file_path)
    if file_ext == ".txt":
        return extract_text_from_txt(file_path)
    if file_ext == ".md":
        return extract_text_from_md(file_path)
    raise Exception("Unsupported file type")
