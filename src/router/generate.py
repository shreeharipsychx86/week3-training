from fastapi import APIRouter

from generation.generate import generate_answer
from schema.models import AskRequest, AskResponse

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask(body: AskRequest):
    output = generate_answer(body.query)

    return {"query": body.query, "answer": output}
