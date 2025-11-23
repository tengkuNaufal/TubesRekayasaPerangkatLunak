import sqlite3

DB_NAME = 'Database.db'

def getConnection():
    """Mengembalikan nama file database (String)"""
    return DB_NAME

def initDB():
    """Inisialisasi tabel awal"""
    conn = sqlite3.connect(getConnection())
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            userId INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    cursor.execute('SELECT * FROM users WHERE username = "admin"')
    if not cursor.fetchone():
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', 
                       ('admin', 'admin123', 'Manager'))
        

    cursor.execute('SELECT * FROM users WHERE username = "demo"')
    if not cursor.fetchone():
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', 
                       ('demo', 'demo123', 'Cashier'))
    
    conn.commit()
    conn.close()
