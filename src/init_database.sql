PRAGMA foreign_keys = ON;

-------------------------------------------------------
-- USERS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
    role TEXT NOT NULL CHECK(role IN ('cashier', 'manager'))
);

-------------------------------------------------------
-- CASHIER (subclass dari User)
-------------------------------------------------------
CREATE TABLE Cashier (
    id INTEGER PRIMARY KEY,
    FOREIGN KEY (id) REFERENCES User(id) ON DELETE CASCADE
);

-------------------------------------------------------
-- MANAGER (subclass dari User)
-------------------------------------------------------
CREATE TABLE Manager (
    id INTEGER PRIMARY KEY,
    FOREIGN KEY (id) REFERENCES User(id) ON DELETE CASCADE
);

-------------------------------------------------------
-- MEMBERS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    point INTEGER DEFAULT 0,
    phoneNumber TEXT
);

-------------------------------------------------------
-- PRODUCTS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    quantity INTEGER NOT NULL,
    category TEXT
);

-------------------------------------------------------
-- RECEIPTS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL, -- List produk belum ada
    totalPayment REAL NOT NULL
);

-------------------------------------------------------
-- RECEIPT_ITEMS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS receipt_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    receiptId INTEGER NOT NULL,
    productId INTEGER NOT NULL,
    qty INTEGER NOT NULL,
    subtotal REAL NOT NULL,

    FOREIGN KEY (receiptId) REFERENCES receipts(id),
    FOREIGN KEY (productId) REFERENCES products(id)
);

-------------------------------------------------------
-- REPORTS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dateRange TEXT,
    type TEXT,
    data TEXT
);

-------------------------------------------------------
-- PROMOS
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS promos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    startDate TEXT NOT NULL,
    endDate TEXT NOT NULL,
    type TEXT NOT NULL CHECK(type IN ('discount', 'buyxgety')),
    toProduct INTEGER,
    FOREIGN KEY(toProduct) REFERENCES products(id)
);

-------------------------------------------------------
-- DISCOUNT PROMO
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS discount_promos (
    promoId INTEGER PRIMARY KEY,
    discountType TEXT NOT NULL,
    discountValue REAL NOT NULL,
    FOREIGN KEY (promoId) REFERENCES promos(id)
);

-------------------------------------------------------
-- BUY X GET Y PROMO
-------------------------------------------------------
CREATE TABLE IF NOT EXISTS buyxgety_promos (
    promoId INTEGER PRIMARY KEY,
    buyQty INTEGER NOT NULL,
    freeQty INTEGER NOT NULL,
    freeProduct INTEGER NOT NULL,

    FOREIGN KEY (promoId) REFERENCES promos(id),
    FOREIGN KEY (freeProduct) REFERENCES products(id)
);
