import sqlite3
from src.model.Database import getConnection

# --- ENTITY ---
class Member:
    def __init__(self, id=None, name=None, phoneNumber=None, point=0):
        self.id = id
        self.name = name
        self.phoneNumber = phoneNumber
        self.point = point

# --- REPOSITORY ---
class MemberRepository:
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()

    def createTable(self):
        self.c.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone_number TEXT NOT NULL,
                point INTEGER DEFAULT 0
            )
        ''')
        self.conn.commit()

    def getAllMembers(self):
        self.c.execute("SELECT id, name, phone_number, point FROM members")
        rows = self.c.fetchall()
        return [Member(*row) for row in rows]

    def searchMembers(self, keyword):
        query = f"%{keyword}%"
        self.c.execute("""
            SELECT id, name, phone_number, point FROM members 
            WHERE name LIKE ? OR phone_number LIKE ?
        """, (query, query))
        rows = self.c.fetchall()
        return [Member(*row) for row in rows]
    
    def checkPhoneNumberExist(self, phoneNumber):
        """Mengecek apakah phone_number sudah digunakan atau belum"""
        return self.searchMembers(phoneNumber) != []

    def createMember(self, member: Member):
        self.c.execute("""
            INSERT INTO members (name, phone_number, point)
            VALUES (?, ?, ?)
        """, (member.name, member.phoneNumber, member.point))
        self.conn.commit()

    def updateMember(self, member: Member):
        self.c.execute("""
            UPDATE members 
            SET name = ?, phone_number = ?, point = ?
            WHERE id = ?
        """, (member.name, member.phoneNumber, member.point, member.id))
        self.conn.commit()

    def deleteMember(self, member_id):
        self.c.execute("DELETE FROM members WHERE id = ?", (member_id,))
        self.conn.commit()

    def getMemberByID(self, member_id):
        self.c.execute("SELECT id, name, phone_number, point FROM members WHERE id = ?", (member_id,))
        result = self.c.fetchone()
        return Member(*result) if result else None
