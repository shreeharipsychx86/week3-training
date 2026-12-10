from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    unstructured_disable_notice: int = 1
    loader_chunking_strategy: str
    loader_max_characters: int
    index_name: str
    index_metric: str
    index_embedding_dimension: int
    index_cloud: str
    index_region: str
    gemini_api_key: str
    pinecone_api_key: str
    embedding_model_name: str
    chat_model_name: str
    langsmith_tracing: str
    langsmith_endpoint: str
    langsmith_api_key: str
    langsmith_agent_id: str
    langsmith_agent_environment: str
    chunk_size: int
    chunk_overlap: int
    k: int = 10
    allowed_mime_types: list[str] = ["pdf"]
    system_prompt_path: str
    persist_directory: str


config = Config()
