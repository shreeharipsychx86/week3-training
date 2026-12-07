from langchain_core.runnables import RunnablePassthrough

from client.embedding import get_embedding_model
from client.llm import get_chat_model
from client.retriever import get_retriever
from client.vector_store import get_vector_store
from config import config
from logger import get_logger
from prompts.prompt import prompt_template
import json

logger = get_logger(__name__)

embedding = get_embedding_model(
    config.embedding_model_name,
    config.pinecone_api_key,
)
llm = get_chat_model(
    model_name=config.chat_model_name,
    api_key=config.gemini_api_key,
)
vector_store = get_vector_store(
    index_name=config.index_name, embedding=embedding, api_key=config.pinecone_api_key
)
retriever = get_retriever(
    vector_store=vector_store,
    k=config.k,
)


def format_docs(docs):
    """Format retreived documents into a single string."""
    # docs_list = {"source": doc[0].metadata.get("source"),"page_content":doc[0].page_content}
    return json.dumps([{"source": doc[0].metadata.get("source"),"page_content":doc[0].page_content} for doc in docs],ensure_ascii=False)


def retrieval_chain_without_lcel(query: str):

    docs = retriever.invoke(query)
    context = format_docs(docs)
    messages = prompt_template.format_messages(context=context, question=query)
    response = llm.invoke(messages)
    return response.text


def create_retrieval_chain_with_lcel():
    retrieval_chain = (
        RunnablePassthrough.assign(
            context=(lambda x: x["question"]) | retriever | format_docs
        )
        | prompt_template
        | llm
        # | StrOutputParser()
    )
    return retrieval_chain


def generate_answer(query: str):
    # output = retrieval_chain_without_lcel(query)
    chain = create_retrieval_chain_with_lcel()
    output = chain.invoke({"question": query})
    return output
