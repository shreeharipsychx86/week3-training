from client.embedding import get_embedding_model
from client.retriever import get_retriever
from client.vector_store import get_vector_store
from config import config
from helper.document import get_retrieved_documents


def retrieve(query: str):

    try:
        embedding = get_embedding_model(
            config.embedding_model_name,
            api_key=config.pinecone_api_key,
        )
        vector_store = get_vector_store(
            index_name=config.index_name,
            embedding=embedding,
            api_key=config.pinecone_api_key,
        )

        retriever = get_retriever(vector_store=vector_store, k=config.k)
        documents = retriever.invoke(query)

        documents = get_retrieved_documents(documents)
        return documents
    except Exception:
        return None
