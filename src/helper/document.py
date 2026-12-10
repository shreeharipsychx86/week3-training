from langchain_core.documents import Document


class DocumentHelper:

    def get_documents(self,documents):
        return [
            Document(
                metadata={"source": document.metadata.get("filename")},
                page_content=document.page_content,
            )
            for document in documents
        ]


    def get_retrieved_documents(self,documents):
        return [
            {
                "metadata": {"source": document[0].metadata.get("source")},
                "page_content": document[0].page_content,
                "score": round(document[1], 2),
            }
            for document in documents
        ]
