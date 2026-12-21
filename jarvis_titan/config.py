"""Small, dependency-free configuration helpers."""
import os
from pathlib import Path

APP_NAME = "J.A.R.V.I.S. TITAN"
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "jarvis.db"
HOST = "127.0.0.1"
PORT = int(os.environ.get("JARVIS_PORT", "8765"))
