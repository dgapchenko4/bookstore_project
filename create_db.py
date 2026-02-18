import sqlite3, os
if os.path.exists('db.db'):
    os.remove('db.db')
con = sqlite3.connect('db.db')

con.execute("""
    CREATE TABLE Users (
        id INTEGER PRIMARY KEY,
        role TEXT,
        name TEXT,
        login TEXT,
        password TEXT
    )   
""")

con.execute("""
    CREATE TABLE Products (
        article TEXT PRIMARY KEY,
        name TEXT,
        price REAL CHECK (price >= 0),
        cat TEXT,
        stock INT
    ) 
""")

con.execute("""
    CREATE TABLE Orders (
        id INTEGER PRIMARY KEY,
        date TEXT,
        user INT,
        status TEXT DEFAULT 'новый'
    )  
""")

con.execute("""
    CREATE TABLE Items (
        id INTEGER PRIMARY KEY,
        order_id INT,
        product TEXT,
        quantity INT CHECK(quantity > 0)
    )      
""")
print("БД готова.")
con.commit()
con.close()