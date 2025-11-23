# src/model/UserModel.py
import sqlite3
from ..database import getConnection

class User:
    """
    Data Transfer Object (DTO)
    """
    def __init__(self, userId=None, username=None, password=None, role=None):
        self.userId = userId
        self.username = username
        self.password = password
        self.role = role

class UserRepository:
    """
    Repository Pattern untuk akses database
    """
    def __init__(self):
        self.dbName = getConnection()

    def _getConn(self):
        conn = sqlite3.connect(self.dbName)
        conn.row_factory = sqlite3.Row
        return conn

    def createUser(self, username, password, role):
        conn = self._getConn()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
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
        conn = self._getConn()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT userId, username, password, role FROM users WHERE username = ?", (username,))
            row = cursor.fetchone()
            if row:
                return User(
                    userId=row["userId"],
                    username=row["username"],
                    password=row["password"],
                    role=row["role"]
                )
            return None
        finally:
            conn.close()

    def getAllUsers(self):
        conn = self._getConn()
        cursor = conn.cursor()
        users = []
        try:
            cursor.execute("SELECT userId, username, password, role FROM users")
            rows = cursor.fetchall()
            for row in rows:
                users.append(User(
                    userId=row["userId"],
                    username=row["username"],
                    password=row["password"],
                    role=row["role"]
                ))
            return users
        finally:
            conn.close()

    def deleteUser(self, userId):
        conn = self._getConn()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM users WHERE userId = ?", (userId,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()

    def updatePasswordByUsername(self, username, newPassword):
        conn = self._getConn()
        cursor = conn.cursor()
        try:
            # Cek dulu apakah user ada
            cursor.execute("SELECT userId FROM users WHERE username = ?", (username,))
            if not cursor.fetchone():
                return False
            
            cursor.execute("UPDATE users SET password = ? WHERE username = ?", (newPassword, username))
            conn.commit()
            return True
        finally:
            conn.close()