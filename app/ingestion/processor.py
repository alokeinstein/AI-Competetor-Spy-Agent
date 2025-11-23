import os
from bs4 import BeautifulSoup
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import logging

# TEACHING: This module handles "Ingestion".
# 1. Clean the HTML to get raw text.
# 2. Chunk the text into smaller pieces (for the LLM).
# 3. Embed the chunks (convert to numbers).
# 4. Store in Vector DB.

logger = logging.getLogger(__name__)

class IngestionProcessor:
    def __init__(self):
        # TEACHING: We use a local embedding model to keep costs $0.
        # 'all-MiniLM-L6-v2' is a small, fast, and decent model for English text.
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        # TEACHING: Chroma is our Vector Database. It stores the embeddings locally in ./data/chroma.
        self.vector_store = Chroma(
            collection_name="competitor_docs",
            embedding_function=self.embeddings,
            persist_directory=os.getenv("CHROMA_DB_DIR", "./data/chroma")
        )
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

    def clean_html(self, html_content: str) -> str:
        """Uses BeautifulSoup to extract visible text from HTML."""
        soup = BeautifulSoup(html_content, "html.parser")
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
            
        text = soup.get_text()
        
        # Break into lines and remove leading/trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # Break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # Drop blank lines
        text = '\n'.join(chunk for chunk in chunks if chunk)
        return text

    def process_and_store(self, text: str, metadata: dict):
        """
        Splits text into chunks, generates embeddings, and stores in Chroma.
        """
        docs = [Document(page_content=text, metadata=metadata)]
        splits = self.text_splitter.split_documents(docs)
        
        if splits:
            self.vector_store.add_documents(splits)
            logger.info(f"Stored {len(splits)} chunks for {metadata.get('url')}")
        else:
            logger.warning(f"No text extracted for {metadata.get('url')}")

    def search_similar(self, query: str, k: int = 3):
        """Retrieves the k most similar documents to the query."""
        return self.vector_store.similarity_search(query, k=k)
