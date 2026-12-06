from config import config
from ingestion.chunker import chunk_documents
from ingestion.indexer import index_documents
from ingestion.loader import load_documents
from logger import get_logger


def ingest(files: list[str]):

    logger = get_logger()
    index_name = config.index_name
    documents = load_documents(
        file_path=files,
        chunking_strategy=config.loader_chunking_strategy,
        max_characters=config.loader_max_characters,
    )
    chunks = chunk_documents(
        documents=documents,
        chunk_size=config.chunk_size,
        chunk_overlap=config.chunk_overlap,
    )
    index_documents(chunks, index_name)
    return files
