from dotenv import load_dotenv
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec

from client.embedding import get_embedding_model
from config import config


def index_documents(documents, index_name):
    load_dotenv()
    pc = Pinecone(api_key=config.pinecone_api_key)

    if not pc.has_index(index_name):
        pc.create_index(
            name=index_name,
            dimension=config.index_embedding_dimension,
            metric=config.index_metric,
            spec=ServerlessSpec(cloud=config.index_cloud, region=config.index_region),
        )

    embedding = get_embedding_model(
        model=config.embedding_model_name, api_key=config.pinecone_api_key
    )
    PineconeVectorStore.from_documents(
        documents,
        embedding=embedding,
        index_name=index_name,
    )
