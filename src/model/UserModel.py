# src/model/UserModel.py
import sqlite3
from ..database import getConnection

class User:
    """
    Data Transfer Object (DTO) untuk merepresentasikan satu baris user.
    """
    def __init__(self, userID=None, username=None, password=None, role=None):
        self.userID = userID
        self.username = username
        self.password = password
        self.role = role

class UserRepository:
    """
    Menangani koneksi database dan query SQL (Repository Pattern).
    """
    def __init__(self):
        self.db_name = getConnection()

    def _get_conn(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn

    def createUser(self, username, password, role):
        conn = self._get_conn()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, pass_user, role) VALUES (?, ?, ?)",
                (username, password, role)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False # Username duplikat
        except Exception as e:
            print(f"Error createUser: {e}")
            return False
        finally:
            conn.close()

    def getUserByUsername(self, username):
        conn = self._get_conn()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT userID, username, pass_user, role FROM users WHERE username = ?", (username,))
            row = cursor.fetchone()
            if row:
                return User(
                    userID=row["userID"],
                    username=row["username"],
                    password=row["pass_user"],
                    role=row["role"]
                )
            return None
        finally:
            conn.close()

    def getAllUsers(self):
        conn = self._get_conn()
        cursor = conn.cursor()
        users = []
        try:
            cursor.execute("SELECT userID, username, pass_user, role FROM users")
            rows = cursor.fetchall()
            for row in rows:
                users.append(User(
                    userID=row["userID"],
                    username=row["username"],
                    password=row["pass_user"],
                    role=row["role"]
                ))
            return users
        finally:
            conn.close()

    def deleteUser(self, userID):
        conn = self._get_conn()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM users WHERE userID = ?", (userID,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    def updatePasswordByUsername(self, username, new_password):
        conn = self._get_conn()
        cursor = conn.cursor()
        try:
            # Cek dulu apakah user ada
            cursor.execute("SELECT userID FROM users WHERE username = ?", (username,))
            if not cursor.fetchone():
                return False
            
            cursor.execute("UPDATE users SET pass_user = ? WHERE username = ?", (new_password, username))
            conn.commit()
            return True
        finally:
            conn.close()