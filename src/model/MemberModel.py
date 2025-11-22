import sqlite3
from model.Database import getConnection

class Member :
    # ========== Inisialisasi ===========
    def __init__(self, id, name, point, phoneNumber):
        self._id = id
        self._name = name
        self._point = point
        self._phoneNumber = phoneNumber
        
        
class MemberRepository:
    # ========= Konstruktor ========
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                point INTEGER DEFAULT 0,
                phone_number TEXT NOT NULL
            )
        ''')
        self.conn.commit()
        
    def close(self):
        self.conn.close()

    # ========= Selektor ========
    def getID(self):
        return self._id
    def getName(self):
        return self._name
    def getPoint(self):
        return self._point
    def getPhoneNumber(self):
        return self._phoneNumber
    
    # ======== Konstruktor =========
    def setID(self, id):
        self._id = id
    def setName(self, name):
        self._name = name
    def setPoint(self, point):
        self._point = point
    def setPhoneNumber(self, phoneNumber):
        self._phoneNumber = phoneNumber

    # ========== Other Functions ===========
    def addPoint(self, pts):
        self._point += pts
    def redeemPoints(self, amount):
        if self._point < amount:
            return False
        else :
            self._point -= amount
            return True
    def updateMemberInfo(self, name=None, phoneNumber=None):
        if name :
            self._name = name
        if phoneNumber :
            self._phoneNumber = phoneNumber
    def getMemberInfo(self):
        return {
            "ID": self._id,
            "Nama": self._name,
            "No HP": self._phoneNumber,
            "Point": self._point
        }
    
    def saveState(self):
        """
        Fungsi untuk menyimpan kondisi (state) terkini objek ke database.
        Setara dengan SQL: UPDATE
        """
        try:
            # Kita update SEMUA kolom berdasarkan data yang ada di memori saat ini
            self.c.execute('''
                UPDATE members 
                SET name = ?, phone_number = ?, point = ?
                WHERE member_id = ?
            ''', (self._name, self._phoneNumber, self._point, self._id))
            
            if self.c.rowcount == 0:
                print("Info: Tidak ada data yang diupdate (Mungkin ID member belum terdaftar/add_member dulu).")
            else:
                self.conn.commit()
                print("Sukses: Data member berhasil disimpan (State Updated).")
                
        except Exception as e:
            print(f"Gagal menyimpan state: {e}")
        finally:
            self.conn.close()
    def add_member(self):
        """
        Fungsi untuk mendaftarkan member baru ke database.
        Setara dengan SQL: INSERT
        """
        try:
            self.c.execute('''
                INSERT INTO members (member_id, name, phone_number, point)
                VALUES (?, ?, ?, ?)
            ''', (self._id, self._name, self._phoneNumber, self._point))
            
            self.conn.commit()
            print(f"Sukses: Member {self.name} berhasil ditambahkan ke database.")
            return True
            
        except sqlite3.IntegrityError:
            # Error ini muncul jika ID member sudah ada
            print(f"Gagal: Member dengan ID {self._id} sudah ada.")
            return False
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")
            return False
        finally:
            self.conn.close()