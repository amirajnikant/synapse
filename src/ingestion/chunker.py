from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.db.session import get_db
from src.db.models import Page, Chunk  # add Chunk model
from src.db.ingestion_store import save_chunk


splitter = RecursiveCharacterTextSplitter(
    chunk_size    = 500,
    chunk_overlap = 50
)


def chunk_pages():
    with get_db() as db:
        pages = db.query(Page).filter(Page.is_chunked == False).all()

        for page in pages:
            print(f"✂️  Chunking: {page.file_name} page {page.page_num}")

            chunks = splitter.split_text(page.content)

            for i, chunk_text in enumerate(chunks):
                chunk = Chunk(
                    file_name  = page.file_name,
                    file_path  = page.file_path,
                    page_num   = page.page_num,
                    chunk_index= i,
                    content    = chunk_text,
                )
                db.add(chunk)

            # mark page as chunked
            page.is_chunked = True

        db.commit()
        print(f"✅ Done: {len(pages)} pages chunked")


if __name__ == "__main__":
    chunk_pages()