# model/database.py
import sqlite3
DB_PATH = "Database.db"

def getConnection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn