from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SRC_ROOT = PROJECT_ROOT / "src"
DB_DIR = SRC_ROOT / "db"
DB_FILE = DB_DIR / "synapse.db"
RAW_PAPERS = PROJECT_ROOT / "data" / "raw_papers"
