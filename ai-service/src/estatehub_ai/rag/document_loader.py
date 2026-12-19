from pathlib import Path
from typing import List
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader,
    UnstructuredExcelLoader,
    JSONLoader,
)
from langchain_core.documents import Document

def load_document(file_path:Path) -> List[Document]:
    extension = file_path.suffix.lower()
    if extension == ".pdf":
        loader = PyPDFLoader(str(file_path))

    elif extension == ".txt":
        loader = TextLoader(str(file_path), encoding="utf-8")

    else:
        raise ValueError(f"unsupported file type: {extension}")

    return loader.load()


def load_all_documents(data_dir: str) -> List[Document]:
    documents = []
    directory = Path(data_dir)
    for file_path in directory.rglob("*"):
        if file_path.is_file():
            try:
                loaded_docs = load_document(file_path)
                documents.extend(loaded_docs)

                print(f"loaded: {file_path.name}")

            except Exception as error:
                print(f"fialed to load{file_path.name}: {error}")

    return documents