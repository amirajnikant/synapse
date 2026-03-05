from datetime import datetime
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text
from src.db.database import Base


class Paper(Base):
    __tablename__ = "papers"

    id          = Column(Integer,  primary_key=True, autoincrement=True)
    file_name   = Column(String,   nullable=False)
    file_path   = Column(String,   unique=True, nullable=False)
    full_text   = Column(Text,     nullable=True)
    title       = Column(String,   nullable=True)
    problem     = Column(Text,     nullable=True)
    method      = Column(Text,     nullable=True)
    results     = Column(Text,     nullable=True)
    author      = Column(Text,     nullable=True)
    keywords    = Column(Text,     nullable=True)
    total_pages = Column(Integer,  nullable=True)
    format      = Column(String,   nullable=True)
    claims      = Column(Text,     nullable=True)
    limitations = Column(Text,     nullable=True)
    future_work = Column(Text,     nullable=True)
    is_chunked  = Column(Boolean,  default=False)
    is_embedded = Column(Boolean,  default=False)
    is_graphed  = Column(Boolean,  default=False)
    created_at  = Column(DateTime, default=datetime.now)


class Page(Base):
    __tablename__ = "pages"

    id          = Column(Integer,  primary_key=True, autoincrement=True)
    content     = Column(Text,     nullable=True)
    file_name   = Column(String,   nullable=True)
    file_path   = Column(String,   nullable=True)
    source      = Column(String,   nullable=True)
    title       = Column(String,   nullable=True)
    author      = Column(Text,     nullable=True)
    keywords    = Column(Text,     nullable=True)
    total_pages = Column(Integer,  nullable=True)
    format      = Column(String,   nullable=True)
    page_num    = Column(Integer,  nullable=False)
    page_text   = Column(Text,     nullable=True)
    is_chunked  = Column(Boolean,  default=False)   # ← added
    created_at  = Column(DateTime, default=datetime.now)


class Chunk(Base):
    __tablename__ = "chunks"

    id          = Column(Integer,  primary_key=True, autoincrement=True)
    file_name   = Column(String,   nullable=True)
    file_path   = Column(String,   nullable=True)
    page_num    = Column(Integer,  nullable=True)
    chunk_index = Column(Integer,  nullable=True)
    content     = Column(Text,     nullable=True)
    is_embedded = Column(Boolean,  default=False)
    created_at  = Column(DateTime, default=datetime.now)