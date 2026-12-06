from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone


def get_vector_store(index_name: str, embedding, api_key: str):
    return PineconeVectorStore(
        index_name=index_name, embedding=embedding, pinecone_api_key=api_key
    )


def check_store(api_key=None, index_name=None) -> bool:
    if api_key is None or index_name is None:
        return False

    try:
        pc = Pinecone(api_key=api_key)
        index = pc.Index(name=index_name)

        if index:
            return True

    except Exception:
        return False

    return False
