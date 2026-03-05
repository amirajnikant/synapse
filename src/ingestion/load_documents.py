import os
from langchain_community.document_loaders import PyMuPDFLoader
from src.config.paths import RAW_PAPERS
from src.db.ingestion_store import init_db, save_page, save_paper


def load_documents():
    init_db()

    for file_name in os.listdir(RAW_PAPERS):
        if file_name.endswith(".pdf"):
            file_path = os.path.join(RAW_PAPERS, file_name)

            loader = PyMuPDFLoader(file_path)
            docs = loader.load()

            # Save each page separately
            for i, page in enumerate(docs, start=1):
                save_page(
                    content=page.page_content,
                    file_name=page.metadata.get("source"),
                    page_num=i
                )

            # Combine full text for paper (OUTSIDE the page loop)
            full_text = "".join(page.page_content for page in docs)

            # Save paper once per file, skip if already exists
            save_paper(
                file_name=file_name,
                file_path=file_path,
                full_text=full_text
            )

            print(f"{file_name} -> {len(docs)} pages -> stored")

    print("Done: all PDFs ingested")


if __name__ == "__main__":
    load_documents()