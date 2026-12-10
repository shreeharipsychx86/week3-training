from langchain_core.runnables import chain
from langchain_pinecone import PineconeVectorStore
from langchain_chroma import Chroma
from chromadb import PersistentClient
from config import config
class ChromaVectorStore:

    def get_vector_store(self, index_name: str, embedding):

        return Chroma(collection_name=index_name, embedding_function=embedding, persist_directory=config.persist_directory)

        # return PineconeVectorStore(
        #     index_name=index_name, embedding=embedding, pinecone_api_key=api_key
        # )


    def check_store(self) -> bool:
        try:
            client = PersistentClient(path=config.persist_directory)
            return True
        except:
            return False

    def get_retriever(self, vector_store: Chroma, k: int):
        
        @chain
        def retriever(query: str):
            docs = vector_store.similarity_search_with_score(
                query=query,
                k=k,
            )

            return docs

        return retriever