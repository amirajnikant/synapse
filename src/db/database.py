from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base

from src.config.paths import DB_DIR, DB_FILE

DB_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_URL = f"sqlite:///{DB_FILE.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False,
)

Base = declarative_base()
