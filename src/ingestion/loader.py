from langchain_unstructured import UnstructuredLoader


def load_documents(file_path, chunking_strategy, max_characters):
    loader = UnstructuredLoader(
        file_path=file_path,
        languages=["eng"],
        chunking_strategy=chunking_strategy,
        max_characters=max_characters,
    )
    documents = loader.load()

    return documents
