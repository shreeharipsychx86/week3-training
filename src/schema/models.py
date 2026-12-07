from enum import StrEnum

from pydantic import BaseModel, Field


class GroundedCitation(BaseModel):
    source: str = Field(
        description="Exact source filename from the retrieved chunk metadata"
    )
    quote: str | None = Field(
        default=None,
        max_length=1500,
        description="Short exact snippet from the chunk supporting the claim, if applicable",
    )


class LLMInvoiceAnswer(BaseModel):
    answer: str = Field(
        min_length=1,
        description="Grounded answer using only retrieved context, or a clear abstention statement",
    )
    abstained: bool = Field(
        description="True when the retrieved context lacks sufficient information to answer accurately",
    )
    citations: list[GroundedCitation] = Field(
        default_factory=list,
        description="Sources supporting the answer; empty list when abstained is True",
    )


class Status(StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"


class Services(BaseModel):
    vector_store_ok: bool
    embedding_model_ok: bool
    llm_ok: bool


class HealthResponse(BaseModel):
    status: Status
    services: Services


class InvoiceUploadResponse(BaseModel):
    filenames: list[str]


class InvoiceIngestResponse(BaseModel):
    uploads: list[str]


class RetrieveResponse(BaseModel):
    grounds: list[dict]


class AskResponse(BaseModel):
    query: str
    answer: LLMInvoiceAnswer


class AskRequest(BaseModel):
    query: str
