from fastapi import APIRouter, HTTPException, status

from client.embedding import Embedder
from client.llm import LLM
from client.vector_store import ChromaVectorStore
from config import config
from schema.models import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health():
    lm = LLM()
    embedder = Embedder()
    vector_store = ChromaVectorStore()

    embedding_ok = embedder.check_embedding(
        model=config.embedding_model_name, api_key=config.gemini_api_key
    )
    vector_store_ok = vector_store.check_store()
    llm_ok = lm.check_llm(model=config.chat_model_name, api_key=config.gemini_api_key)

    if not vector_store_ok or not llm_ok or not embedding_ok:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail={
                "status": "degraded",
                "services": {
                    "vector_store_ok": vector_store_ok,
                    "embedding_model_ok": embedding_ok,
                    "llm_ok": llm_ok,
                },
            },
        )

    return {
        "status": "healthy",
        "services": {
            "vector_store_ok": vector_store_ok,
            "embedding_model_ok": embedding_ok,
            "llm_ok": llm_ok,
        },
    }
