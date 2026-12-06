from langchain_text_splitters import RecursiveCharacterTextSplitter

from helper.document import get_documents


def chunk_documents(documents, chunk_size: int, chunk_overlap: int):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    chunks = splitter.split_documents(documents)

    chunks = get_documents(chunks)
    return chunks
