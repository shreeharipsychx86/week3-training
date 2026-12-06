from langchain_core.runnables import chain
from langchain_pinecone import PineconeVectorStore


def get_retriever(vector_store: PineconeVectorStore, k: int):

    @chain
    def retriever(query: str):
        docs = vector_store.similarity_search_with_relevance_scores(
            query=query,
            k=k,
        )

        return docs

    return retriever
