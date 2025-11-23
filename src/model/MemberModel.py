import sqlite3
from model.database import getConnection

class Member :
    # ========== Inisialisasi ===========
    def InitDB():
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                point INTEGER DEFAULT 0,
                phone_number TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
    def Connect():
        return sqlite3.connect(getConnection())
    
    def __init__(self, id, name, point, phoneNumber):
        self._id = id
        self._name = name
        self._point = point
        self._phoneNumber = phoneNumber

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
    
    def save_state(self):
        """
        Fungsi untuk menyimpan kondisi (state) terkini objek ke database.
        Setara dengan SQL: UPDATE
        """
        conn = sqlite3.connect(getConnection())
        cursor = conn.cursor()
        
        try:
            # Kita update SEMUA kolom berdasarkan data yang ada di memori saat ini
            cursor.execute('''
                UPDATE members 
                SET name = ?, phone_number = ?, point = ?
                WHERE id = ?
            ''', (self._name, self._phoneNumber, self._point, self._id))
            
            if cursor.rowcount == 0:
                print("Info: Tidak ada data yang diupdate (Mungkin ID member belum terdaftar/add_member dulu).")
            else:
                conn.commit()
                print("Sukses: Data member berhasil disimpan (State Updated).")
                
        except Exception as e:
            print(f"Gagal menyimpan state: {e}")
        finally:
            conn.close()
    def add_member(self):
        """
        Fungsi untuk mendaftarkan member baru ke database.
        Setara dengan SQL: INSERT
        """
        conn = Member.Connect()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO members (name, phone_number, point)
                VALUES (?, ?, ?, ?)
            ''', (self._name, self._phoneNumber, self._point))
            
            conn.commit()
            print(f"Sukses: Member {self._name} berhasil ditambahkan ke database.")
            return True
            
        except sqlite3.IntegrityError:
            # Error ini muncul jika ID member sudah ada
            print(f"Gagal: Member dengan ID {self._id} sudah ada.")
            return False
        except Exception as e:
            print(f"Terjadi kesalahan: {e}")
            return False
        finally:
            conn.close()