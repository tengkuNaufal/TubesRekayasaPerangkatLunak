import sqlite3
from model.Database import getConnection

class Member :
    # ========== Inisialisasi ===========
    def __init__(self, id, name, point, phoneNumber):
        self.id = id
        self.name = name
        self.point = point
        self.phoneNumber = phoneNumber
        
        
class MemberRepository:
    # ========= Konstruktor ========
    def __init__(self):
        self.conn = sqlite3.connect(getConnection())
        self.c = self.conn.cursor()
        self.createTable()
        
    def createTable(self):
        self.c.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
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
        return self.id
    def getName(self):
        return self.name
    def getPoint(self):
        return self.point
    def getPhoneNumber(self):
        return self.phoneNumber
    
    # ======== Konstruktor =========
    def setID(self, id):
        self.id = id
    def setName(self, name):
        self.name = name
    def setPoint(self, point):
        self.point = point
    def setPhoneNumber(self, phoneNumber):
        self.phoneNumber = phoneNumber

    # ========== Other Functions ===========
    def addPoint(self, pts):
        self.point += pts
    def redeemPoints(self, amount):
        if self.point < amount:
            return False
        else :
            self.point -= amount
            return True
    def updateMemberInfo(self, name=None, phoneNumber=None):
        if name :
            self.name = name
        if phoneNumber :
            self.phoneNumber = phoneNumber
    def getMemberInfo(self):
        return {
            "ID": self.id,
            "Nama": self.name,
            "No HP": self.phoneNumber,
            "Point": self.point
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
                WHERE id = ?
            ''', (self.name, self.phoneNumber, self.point, self.id))
            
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
                INSERT INTO members (name, phone_number, point)
                VALUES (?, ?, ?)
            ''', (self.name, self.phoneNumber, self.point))
            
            self.conn.commit()
            
            # Opsional: Ambil ID yang baru saja dibuat
            self.id = self.c.lastrowid
            print(f"Sukses: Member {self.name} berhasil ditambahkan dengan ID {self.id}.")
            return True
            
        except sqlite3.IntegrityError:
            print(f"Gagal: Terjadi duplikasi data.")
            return False
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")
            return False
        finally:
            self.conn.close()