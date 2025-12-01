# utils.py

from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_text_recursive(text, chunk_size=400, chunk_overlap=80):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks = splitter.split_text(text) 
    return chunks


def chunk_text(text, size=400, overlap=80):

    return split_text_recursive(text, chunk_size=size, chunk_overlap=overlap)
