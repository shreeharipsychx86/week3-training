from langchain_pinecone import PineconeEmbeddings


def get_embedding_model(model: str, api_key: str):
    return PineconeEmbeddings(model=model, pinecone_api_key=api_key)


def check_embedding(model: str, api_key: str):
    if model is None or api_key is None:
        return False

    try:
        embedding = get_embedding_model(model=model, api_key=api_key)
        if embedding:
            return True

    except Exception:
        return False

    return False
