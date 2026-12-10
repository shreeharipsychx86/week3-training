from langchain_text_splitters import RecursiveCharacterTextSplitter

from helper.document import DocumentHelper



class Chunker:

    def __init__(self, chunk_size: int, chunk_overlap: int):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.doc_helper = DocumentHelper()
    
    def chunk_documents(self, documents):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size, chunk_overlap=self.chunk_overlap
        )
        chunks = splitter.split_documents(documents)

        chunks = self.doc_helper.get_documents(chunks)
        return chunks
