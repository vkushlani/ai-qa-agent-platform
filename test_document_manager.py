from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from app_document_manager import (
    process_document,
    create_document_chunks
)

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

file_path = Path(
    input("Enter document file path: ").strip().strip('"')
)

try:

    documents = process_document(
        file_path.name,
        file_path.read_bytes(),
        llm
    )

    chunks = create_document_chunks(documents)

    print("\nDOCUMENT PROCESSING RESULTS")
    print("Status: SUCCESS")
    print("Filename:", file_path.name)
    print("Extracted sections:", len(documents))
    print("Total chunks:", len(chunks))

    for i, doc in enumerate(documents, start=1):

        print(f"\n--- Section {i} ---")
        print("Metadata:", doc.metadata)
        print(doc.page_content[:2000])

except Exception as error:

    print("\nDOCUMENT PROCESSING RESULTS")
    print("Status: FAILED")
    print("Filename:", file_path.name)
    print("Error type:", type(error).__name__)
    print("Reason:", str(error))
    print("Document rejected safely.")