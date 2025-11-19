import sqlite3
from model.Database import getConnection

class User:

    def __init__(self, userID=None, username=None, password=None, role=None):
        self.userID = userID
        self.username = username
        self.password = password
        self.role = role
    
def initDB():
    conn = sqlite3.connect(getConnection())
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            userID INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            pass_user TEXT NOT NULL,
            role TEXT NOT NULL
        );
    """)
    conn.commit()
    conn.close()

    @staticmethod
    def createUser(username, password, role):
        conn = None
        try:
            conn = sqlite3.connect(getConnection())
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO users (username, pass_user, role) VALUES (?, ?, ?)",
                (username, password, role)
            )

            conn.commit()
            return cur.lastrowid

        except sqlite3.IntegrityError:
            print(f"Username '{username}' already exists.")
            return None

        except Exception as e:
            print("Unexpected error:", e)
            return None

        finally:
            if conn:
                conn.close()

    @staticmethod
    def getAllUserAttributes(username):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("""
            SELECT userID, username, pass_user, role
            FROM users WHERE username = ?
        """, (username,))

        row = cur.fetchone()
        conn.close()

        if row:
            return User(
                userID=row["userID"],
                username=row["username"],
                password=row["pass_user"],
                role=row["role"]
            )
        return None

 
    @staticmethod
    def getUserID(username):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("SELECT userID FROM users WHERE username = ?", (username,))
        row = cur.fetchone()
        conn.close()
        return row["userID"] if row else None

    @staticmethod
    def getUsername(userID):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("SELECT username FROM users WHERE userID = ?", (userID,))
        row = cur.fetchone()
        conn.close()
        return row["username"] if row else None

    @staticmethod
    def getPassword(userID):
        conn = conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("SELECT pass_user FROM users WHERE userID = ?", (userID,))
        row = cur.fetchone()
        conn.close()
        return row["pass_user"] if row else None

    @staticmethod
    def getRole(userID):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("SELECT role FROM users WHERE userID = ?", (userID,))
        row = cur.fetchone()
        conn.close()
        return row["role"] if row else None

    # --- SETTERS (Q-106 – Q-108) ---
    @staticmethod
    def setUsername(userID, username):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("UPDATE users SET username = ? WHERE userID = ?", (username, userID))
        conn.commit()
        ok = cur.rowcount > 0
        conn.close()
        return ok

    @staticmethod
    def setPassword(userID, password):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("UPDATE users SET pass_user = ? WHERE userID = ?", (password, userID))
        conn.commit()
        ok = cur.rowcount > 0
        conn.close()
        return ok

    @staticmethod
    def setRole(userID, role):
        conn = sqlite3.connect(getConnection())
        cur = conn.cursor()

        cur.execute("UPDATE users SET role = ? WHERE userID = ?", (role, userID))
        conn.commit()
        ok = cur.rowcount > 0
        conn.close()
        return ok
