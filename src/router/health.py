from fastapi import APIRouter, HTTPException, status

from client.embedding import check_embedding
from client.llm import check_llm
from client.vector_store import check_store
from config import config
from schema.models import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health():
    vector_store_ok = check_store(
        api_key=config.pinecone_api_key, index_name=config.index_name
    )
    llm_ok = check_llm(model=config.chat_model_name, api_key=config.gemini_api_key)
    embedding_ok = check_embedding(
        model=config.embedding_model_name, api_key=config.pinecone_api_key
    )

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
