import sqlite3
from model.Database import getConnection

class User:
    # ---- Konstruktor ----
    def __init__(self, userID=None, username=None, password=None, role=None):
        self.userID = userID
        self.username = username
        self.password = password
        self.role = role


class UserRepository:
    # ---- Konstruktor ----
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                userID INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL
            );
        """)
        self.conn.commit()
        
    def close(self):
        self.conn.close()

    def createUser(self, username, password, role):
        try:
            self.c.execute(
                "INSERT INTO users (username, pass_user, role) VALUES (?, ?, ?)",
                (username, password, role)
            )

            self.conn.commit()
            return self.c.lastrowid

        except sqlite3.IntegrityError:
            print(f"Username '{username}' already exists.")
            return None

        except Exception as e:
            print("Unexpected error:", e)
            return None

        finally:
            if self.conn:
                self.conn.close()

    def getAllUserAttributes(self, username):
        self.c.execute("""
            SELECT userID, username, pass_user, role
            FROM users WHERE username = ?
        """, (username,))

        row = self.c.fetchone()

        if row:
            return User(
                userID=row["userID"],
                username=row["username"],
                password=row["pass_user"],
                role=row["role"]
            )
        return None

 
    def getUserID(self, username):
        self.c.execute("SELECT userID FROM users WHERE username = ?", (username,))
        row = self.c.fetchone()
        return row["userID"] if row else None

    def getUsername(self, userID):
        self.c.execute("SELECT username FROM users WHERE userID = ?", (userID,))
        row = self.c.fetchone()
        return row["username"] if row else None

    def getPassword(self, userID):
        self.conn = self.c.execute("SELECT pass_user FROM users WHERE userID = ?", (userID,))
        row = self.c.fetchone()
        return row["pass_user"] if row else None

    def getRole(self, userID):
        self.c.execute("SELECT role FROM users WHERE userID = ?", (userID,))
        row = self.c.fetchone()
        return row["role"] if row else None

    # --- SETTERS (Q-106 – Q-108) ---
    def setUsername(self, userID, username):
        self.c.execute("UPDATE users SET username = ? WHERE userID = ?", (username, userID))
        self.conn.commit()
        ok = self.c.rowcount > 0
        return ok

    def setPassword(self, userID, password):
        self.c.execute("UPDATE users SET pass_user = ? WHERE userID = ?", (password, userID))
        self.conn.commit()
        ok = self.c.rowcount > 0
        return ok

    def setRole(self, userID, role):
        self.c.execute("UPDATE users SET role = ? WHERE userID = ?", (role, userID))
        self.conn.commit()
        ok = self.c.rowcount > 0
        return ok
