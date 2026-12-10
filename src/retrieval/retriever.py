from client.embedding import Embedder
from client.vector_store import ChromaVectorStore
from config import config
from helper.document import DocumentHelper
from logger import get_logger

logger = get_logger(__name__)

class Retriever:

    def __init__(self):
        self.embedder = Embedder()
        self.chroma_store = ChromaVectorStore()
        self.doc_helper = DocumentHelper()
        
    def retrieve(self, query: str):
        try:
            embedding = self.embedder.get_gemini_embedding(
                model=config.embedding_model_name,
                api_key=config.gemini_api_key,
            )
            vector_store = self.chroma_store.get_vector_store(
                index_name=config.index_name,
                embedding=embedding,            )

            retriever = self.chroma_store.get_retriever(vector_store=vector_store, k=config.k)
            documents = retriever.invoke(query)

            documents = self.doc_helper.get_retrieved_documents(documents)
            return documents
        
        except Exception as e:
            logger.info("%s",e)
            return None
