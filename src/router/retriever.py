from fastapi import APIRouter, HTTPException, status

from logger import get_logger
from retrieval.retriever import Retriever
from schema.models import RetrieveResponse

router = APIRouter()
logger = get_logger(__name__)


@router.post("/retrieve", response_model=RetrieveResponse)
async def retrieve_data(body: dict):

    retriever = Retriever()

    query = body.get("query", "")
    if len(query.strip()) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please provide a valid query",
        )

    data = retriever.retrieve(query)

    if data is not None:
        logger.info("%s", data)
        return {"grounds": data}

    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="Try again later now",
    )
