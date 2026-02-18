import sqlite3
con = sqlite3.connect('db.db')
c = con.cursor()
# Очистка
for t in ['Items', 'Orders', 'Products', 'Users']:
    c.execute(f'DELETE FROM {t}')
c.execute("""
     INSERT INTO Users VALUES (1, 'admin', 'Иван', 'a@a.ru', '123')     
""")
c.execute("""
    INSERT INTO Users VALUES(2, 'user', 'Пётр', 'b@b.ru', '456')    
""")

c.execute("""
    INSERT INTO Products VALUES ('A1', 'Ботинки', 4990, 'Женская', 10)    
""")

c.execute("""
     INSERT INTO Products VALUES ('B2', 'Кроссовки', 3200, 'Мужская', 5)  
""")
c.execute("""
    INSERT INTO Orders VALUES (1, '2025-02-27', 2, 'Новый')      
""")
c.execute("""
    INSERT INTO Items VALUES (1, 1, 'A1', 2)    
""")
c.execute("""
    INSERT INTO Items VALUES (2, 1, 'B2', 1)      
""")
con.commit()
print("Згружено Users(2), Products(2), Orders(1), Items")