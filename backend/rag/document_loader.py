from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeoutError

from langchain_community.document_loaders import (
    PyMuPDFLoader,
    Docx2txtLoader,
    TextLoader,
)

from langchain_core.documents import Document
from openpyxl import load_workbook


class DocumentLoader:
    #Loads PDF, DOCX, TXT, and XLSX files

    def __init__(self, data_directory, pdf_timeout_seconds=60):
        self.data_directory = Path(data_directory)
        self.pdf_timeout_seconds = pdf_timeout_seconds
        self._executor = ThreadPoolExecutor(max_workers=1)

    # PDF

    def _load_pdf_raw(self, file_path):
        loader = PyMuPDFLoader(str(file_path))
        docs = loader.load()

        for doc in docs:
            doc.metadata["source"] = str(file_path)
            doc.metadata["file_type"] = "pdf"

        return docs

    def load_pdf(self, file_path):
        future = self._executor.submit(self._load_pdf_raw, file_path)

        try:
            return future.result(timeout=self.pdf_timeout_seconds)

        except FutureTimeoutError:
            print(
                f"TIMEOUT: {file_path.name} took longer than "
                f"{self.pdf_timeout_seconds}s — skipping this file."
            )
            return []

        except Exception as e:
            print(f"Failed to load PDF {file_path.name}: {e}")
            return []

    # DOCX

    def load_docx(self, file_path):
        try:
            loader = Docx2txtLoader(str(file_path))
            docs = loader.load()

            for doc in docs:
                doc.metadata["source"] = str(file_path)
                doc.metadata["file_type"] = "docx"

            return docs

        except Exception as e:
            print(f"Failed to load DOCX {file_path.name}: {e}")
            return []

    # TXT

    def load_txt(self, file_path):
        try:
            loader = TextLoader(
                str(file_path),
                encoding="utf-8",
            )

            docs = loader.load()

            for doc in docs:
                doc.metadata["source"] = str(file_path)
                doc.metadata["file_type"] = "txt"

            return docs

        except Exception as e:
            print(f"Failed to load TXT {file_path.name}: {e}")
            return []

    # XLSX

    def load_xlsx(self, file_path):
        try:
            workbook = load_workbook(
                filename=file_path,
                read_only=True,
                data_only=True,
            )

        except Exception as e:
            print(f"Failed to load XLSX {file_path.name}: {e}")
            return []

        documents = []

        try:
            for sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
                rows = []

                for row in sheet.iter_rows(values_only=True):
                    values = [
                        str(value).strip()
                        for value in row
                        if value is not None
                    ]
                    if values:
                        rows.append(" | ".join(values))

                if rows:
                    text = "\n".join(rows)
                    documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": str(file_path),
                                "file_type": "xlsx",
                                "sheet": sheet_name,
                            },
                        )
                    )

        except Exception as e:
            print(f"Failed to read XLSX {file_path.name}: {e}")

        finally:
            workbook.close()

        return documents

    # LOAD ALL DOCUMENTS

    def load_all_documents(self):
       
       # Load all supported documents from:

        

        documents = []

        pdf_directory = self.data_directory / "pdf"
        if pdf_directory.exists():
            for file_path in pdf_directory.glob("*.pdf"):
                print(f"Loading PDF: {file_path.name}")
                documents.extend(self.load_pdf(file_path))
        else:
            print(f"PDF directory not found: {pdf_directory}")

        docx_directory = self.data_directory / "docx"
        if docx_directory.exists():
            for file_path in docx_directory.glob("*.docx"):
                print(f"Loading DOCX: {file_path.name}")
                documents.extend(self.load_docx(file_path))
        else:
            print(f"DOCX directory not found: {docx_directory}")

        txt_directory = self.data_directory / "txt"
        if txt_directory.exists():
            for file_path in txt_directory.glob("*.txt"):
                print(f"Loading TXT: {file_path.name}")
                documents.extend(self.load_txt(file_path))
        else:
            print(f"TXT directory not found: {txt_directory}")

        xlsx_directory = self.data_directory / "xlsx"
        if xlsx_directory.exists():
            for file_path in xlsx_directory.glob("*.xlsx"):
                print(f"Loading XLSX: {file_path.name}")
                documents.extend(self.load_xlsx(file_path))
        else:
            print(f"XLSX directory not found: {xlsx_directory}")

        return documents

    def get_document_count(self, documents):
        return len(documents)


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = BASE_DIR / "data"

   
    print("DOCUMENT LOADER TEST")
    
    print(f"Data directory: {DATA_DIR}")

    loader = DocumentLoader(DATA_DIR)
    documents = loader.load_all_documents()

    
    print("DOCUMENT LOADING COMPLETED")
    
    print(f"Total documents/pages loaded: {loader.get_document_count(documents)}")

    if documents:
        print("\nFirst document preview:")
        print(documents[0].page_content[:500])
        print("\nMetadata:")
        print(documents[0].metadata)
    else:
        print("\nWARNING: No documents were loaded.")