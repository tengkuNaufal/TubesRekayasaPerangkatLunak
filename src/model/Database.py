# model/database.py
import sqlite3
from pathlib import Path

# DB_PATH = Path(__file__).resolve().parents[1] / "casync.db"
DB_PATH = "Database.db"

def getConnection():
    # conn = sqlite3.connect(DB_PATH)
    # conn.row_factory = sqlite3.Row
    # return conn
    return DB_PATH