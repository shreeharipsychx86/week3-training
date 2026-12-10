from dotenv import load_dotenv
from langchain_pinecone import PineconeVectorStore
from langchain_chroma import Chroma
from pinecone import Pinecone, ServerlessSpec
from client.embedding import Embedder
from client.vector_store import ChromaVectorStore
from config import config


# def index_documents(documents, index_name):
#     load_dotenv()
#     pc = Pinecone(api_key=config.pinecone_api_key)

#     if not pc.has_index(index_name):
#         pc.create_index(
#             name=index_name,
#             dimension=config.index_embedding_dimension,
#             metric=config.index_metric,
#             spec=ServerlessSpec(cloud=config.index_cloud, region=config.index_region),
#         )

#     embedding = get_embedding_model(
#         model=config.embedding_model_name, api_key=config.pinecone_api_key
#     )
#     PineconeVectorStore.from_documents(
#         documents,
#         embedding=embedding,
#         index_name=index_name,
#     )


class Indexer:

    def __init__(self, index_name: str):
        self.index_name = index_name

    def index_documents(self,documents):
        
        embedder = Embedder()
        chroma_store = ChromaVectorStore()
        embedding = embedder.get_gemini_embedding(model="gemini-embedding-2", api_key=config.gemini_api_key)

        
        vector_store = chroma_store.get_vector_store(index_name=self.index_name, embedding=embedding)
        vector_store.add_documents(documents)