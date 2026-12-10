from config import config
from ingestion.chunker import Chunker
from ingestion.indexer import Indexer
from ingestion.loader import Loader
from logger import get_logger


class Ingester:

    def ingest(self, files: list[str]):

        logger = get_logger()
        index_name = config.index_name
        
        loader = Loader()
        indexer = Indexer(index_name=index_name)
        chunker = Chunker(chunk_size=config.chunk_size,chunk_overlap=config.chunk_overlap)
        
        documents = loader.load_documents(
            file_path=files,
            chunking_strategy=config.loader_chunking_strategy,
            max_characters=config.loader_max_characters,
        )

        chunks = chunker.chunk_documents(
            documents=documents
        )

        indexer.index_documents(chunks)
        
        return files
