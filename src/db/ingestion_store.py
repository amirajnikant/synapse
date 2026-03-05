from src.db.models   import Paper, Page, Chunk
from src.db.database import engine, Base
from src.db.session  import SessionLocal


def init_db():
    Base.metadata.create_all(bind=engine)
    print("✅ DB initialized")


def save_paper(**paper_data):
    db = SessionLocal()
    try:
        # Skip if this file path is already in the DB
        existing = db.query(Paper).filter_by(file_path=paper_data["file_path"]).first()
        if existing:
            print(f"⚠️  Skipping duplicate: {paper_data['file_name']}")
            return existing

        paper = Paper(**paper_data)
        db.add(paper)
        db.commit()
        db.refresh(paper)
        return paper
    finally:
        db.close()


def save_page(**page_data):
    db = SessionLocal()
    try:
        page = Page(**page_data)
        db.add(page)
        db.commit()
        db.refresh(page)
        return page
    finally:
        db.close()


def save_chunk(**chunk_data):
    db = SessionLocal()
    try:
        page = Page(**chunk_data)
        db.add(page)
        db.commit()
        db.refresh(page)
        return page
    finally:
        db.close()


