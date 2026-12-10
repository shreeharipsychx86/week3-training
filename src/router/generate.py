from fastapi import APIRouter

from generation.generation import Generation
from schema.models import AskRequest, AskResponse

router = APIRouter()


@router.post("/ask", response_model=AskResponse)
def ask(body: AskRequest):
    generation = Generation()

    output = generation.generate_answer(body.query)

    return {"query": body.query, "answer": output}
