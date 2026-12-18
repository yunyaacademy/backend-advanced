# 使用 python3 进入 python 运行时
# >>> import sqlite3
# >>> ...


import sqlite3

conn = sqlite3.connect("test.db")   
cur = conn.cursor()                 

# 1. 建表
cur.execute("""
CREATE TABLE films (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title        TEXT,
    language     TEXT,
    release_date TEXT,
    created_at   TEXT
)
""")

# 2. 插入数据
cur.execute(
    "INSERT INTO films (title, language, release_date, created_at) "
    "VALUES ('肖申克的救赎', '英语', '1994-09-23', datetime('now'))"
)
conn.commit()


# 3-1. 查询数据
cur.execute("SELECT * FROM films").fetchall()


# 3-2. 条件查询
cur.execute(
    "INSERT INTO films (title, language, release_date, created_at) "
    "VALUES ('千与千寻', '日语', '2001-07-20', datetime('now'))"
)
cur.execute(
    "INSERT INTO films (title, language, release_date, created_at) "
    "VALUES ('让子弹飞', '汉语', '2010-12-16', datetime('now'))"
)
conn.commit()

cur.execute("SELECT * FROM films WHERE language = '日语'").fetchall()

# 4. 删除数据
cur.execute("DELETE FROM films WHERE id = 2")
conn.commit()

# 5. 修改数据
cur.execute("UPDATE films SET language = '普通话' WHERE id = 3")
conn.commit()

cur.execute("SELECT * FROM films WHERE id = 3").fetchall()

# 6. 删除整张表
cur.execute("DROP TABLE films")
conn.commit()

# 7. SQL 注入，数据泄露
# 用户输入的搜索词
keyword = "肖申克的救赎"      
cur.execute("SELECT * FROM films WHERE title = '" + keyword + "'").fetchall()

keyword = "' OR '1'='1"      
cur.execute("SELECT * FROM films WHERE title = '" + keyword + "'").fetchall()
# SELECT * FROM films WHERE title = '' OR '1'='1'

# 8. 安全地查询数据
cur.execute("SELECT * FROM films WHERE title = ?", ["肖申克的救赎"]).fetchall()

cur.execute("SELECT * FROM films WHERE title = ?", ["' OR '1'='1"]).fetchall()