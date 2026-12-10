from langchain_core.runnables import RunnablePassthrough

from client.embedding import Embedder
from client.llm import LLM
from client.vector_store import ChromaVectorStore
from config import config
from logger import get_logger
from prompts.prompt import prompt_template
import json

logger = get_logger(__name__)


class Generation:

    def __init__(self):

        embedder = Embedder()
        chroma_store = ChromaVectorStore()
        lm = LLM()
        
        self.embedding = embedder.get_gemini_embedding(
            config.embedding_model_name,
            config.gemini_api_key,
        )

        self.llm = lm.get_chat_model(
            model_name=config.chat_model_name,
            api_key=config.gemini_api_key,
        )

        self.vector_store = chroma_store.get_vector_store(
            index_name=config.index_name, embedding=self.embedding
        )

        self.retriever = chroma_store.get_retriever(
            vector_store=self.vector_store,
            k=config.k,
        )


    def format_docs(self, docs):
        """Format retreived documents into a single string."""
        # docs_list = {"source": doc[0].metadata.get("source"),"page_content":doc[0].page_content}
        return json.dumps([{"source": doc[0].metadata.get("source"),"page_content":doc[0].page_content} for doc in docs],ensure_ascii=False)


    def retrieval_chain_without_lcel(self, query: str):

        docs = self.retriever.invoke(query)
        context = self.format_docs(docs)
        messages = prompt_template.format_messages(context=context, question=query)
        response = self.llm.invoke(messages)
        return response.text


    def create_retrieval_chain_with_lcel(self):
        retrieval_chain = (
            RunnablePassthrough.assign(
                context=(lambda x: x["question"]) | self.retriever | self.format_docs
            )
            | prompt_template
            | self.llm
            # | StrOutputParser()
        )
        return retrieval_chain


    def generate_answer(self, query: str):
        # output = retrieval_chain_without_lcel(query)
        chain = self.create_retrieval_chain_with_lcel()
        output = chain.invoke({"question": query})
        return output
