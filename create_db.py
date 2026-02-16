import sqlite3
import os
DB_NAME = 'shoestore.db'
if os.path.exists(DB_NAME):
    print('Старая база {DB_NAME} удалена.')
    # Подключаемся к базе данных.
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()
print("Создана новая база данных: {DB_NAME}")
# Таблица 1 (Пользователи)
cursor.execute("""
CREATE TABLE IF NOT EXISTS Users(
    UserID INTEGER PRIMARY KEY AUTOINCREMENT,
    Role TEXT NOT NULL,
    FullName TEXT NOT NULL,
    Login TEXT NOT NULL UNIQUE,
    Password TEXT NOT NULL
)
""")
print("Таблица Users создана.")
# Таблица 2 Products (Товары)
cursor.execute("""
CREATE TABLE IF NOT EXISTS Products (
    Article TEXT PRIMARY KEY,
    Name TEXT NOT NULL,
    Unit TEXT NOT NULL DEFAULT 'шт.',
    Price REAL NOT NULL CHECK (Price >= 0),
    Supplier TEXT,
    Category TEXT NOT NULL,
    Discount INTEGER DEFAULT 0 CHECK (Discount BETWEEN 0 AND 100),
    Stock INTEGER DEFAULT 0 CHECK (Stock >= 0),
    Description TEXT,
    Photo TEXT
)
""")
print("Таблица Products создана.")
cursor.execute("""
CREATE TABLE IF NOT EXISTS PickupPoints (
    PointId INTEGER PRIMARY KEY,
    Address TEXT NOT NULL UNIQUE
)
""")
print("Таблица PickupPoint создана.")
# Таблица orders (Заказы)
cursor.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    OrderId INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderDate TEXT NOT NULL,
    PickupPoint TEXT NOT NULL,
    CustomerName TEXT NOT NULL,
    PickupCode TEXT NOT NULL,
    Status TEXT NOT NULL DEFAULT "Новый",
    UserID INTEGER,
    FOREIGN KEY (userID) REFERENCES Users(UserID)
)
""")
print('Таблица Orders Создана.')
cursor.execute("""
CREATE TABLE IF NOT EXISTS OrderItems (
    OrderItemID INTEGER PRIMARY KEY AUTOINCREMENT,
    OrderID INTEGER NOT NULL,
    Article TEXT NOT NULL,
    Quantity INTEGER NOT NULL CHECK (quantity > 0),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (Article) REFERENCES Products(Article)
)
""")
print("Таблица OrderItems создана")
conn.commit()
print("Все заказы успешно созданы.")
print("Файл базы данных {DB_NAME}")
conn.close()