from langchain_google_genai import ChatGoogleGenerativeAI

from schema.models import LLMInvoiceAnswer

class LLM:

    def get_chat_model(self,model_name: str, api_key: str) -> ChatGoogleGenerativeAI:
        model = ChatGoogleGenerativeAI(model=model_name, api_key=api_key)
        return model.with_structured_output(
            schema=LLMInvoiceAnswer.model_json_schema(), method="json_schema"
        )


    def check_llm(self,model: str, api_key: str) -> bool:

        if model is None or api_key is None:
            return False

        try:
            chat_model = self.get_chat_model(model, api_key)
            if chat_model:
                return True

        except Exception:
            return False

        return False
