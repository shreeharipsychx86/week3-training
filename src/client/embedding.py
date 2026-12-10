from langchain_pinecone import PineconeEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from logger import get_logger

logger = get_logger(__name__)

class Embedder:

    def get_embedding_model(self, model: str, api_key: str):
        return PineconeEmbeddings(model=model, pinecone_api_key=api_key)

    def get_gemini_embedding(self, model: str, api_key: str):
        return GoogleGenerativeAIEmbeddings(model=model,api_key=api_key)

    def check_embedding(self, model: str, api_key: str):
        if model is None or api_key is None:
            return False

        try:
            embedding = self.get_gemini_embedding(model=model, api_key=api_key)
            if embedding:
                return True

        except Exception as e:
            logger.info("%s",e)
            return False

        return False
