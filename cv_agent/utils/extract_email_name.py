import spacy
import re


def extract_email(text):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return match.group(0) if match else None


nlp = spacy.load("en_core_web_sm")

def extract_name(text):
    doc = nlp(text)

    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text.strip()

            if len(name.split()) >= 2 and len(name.split()) <= 4:
                return name

    return None
