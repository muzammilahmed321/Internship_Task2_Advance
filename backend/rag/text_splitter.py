from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.document_loader import DocumentLoader


class TextSplitter:
    # constructor
    def __init__(self, chunk_size=1000, chunk_overlap=200):

        # initialize chunk size and chunk overlap
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        # initialize splitter
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )

    # define splitter function
    def split_document(self, documents):
        chunks = self.splitter.split_documents(documents)
        return chunks

    # return total number of chunks
    def count_chunks(self, chunks):
        return len(chunks)


# TEST

if __name__ == "__main__":

    # Project root
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Data directory
    DATA_DIR = BASE_DIR / "data"

    # Step 1: Create DocumentLoader object
    loader = DocumentLoader(DATA_DIR)

    # Step 2: Load all documents
    documents = loader.load_all_documents()

    print("DOCUMENT LOADING COMPLETED")
    print(f"Total documents/pages: {len(documents)}")

    # Step 3: Create TextSplitter object
    splitter = TextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # Step 4: Split documents
    chunks = splitter.split_document(documents)

    # Step 5: Display results
    print("TEXT SPLITTING COMPLETED")
    print(f"Total chunks: {splitter.count_chunks(chunks)}")

    # Step 6: Preview first chunk
    if chunks:

        print("\nFirst chunk:")
        print(chunks[0].page_content)

        print("\nFirst chunk metadata:")
        print(chunks[0].metadata)