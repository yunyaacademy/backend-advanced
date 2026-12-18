# 先运行 `python generate-data.py` 生成数据

import sqlite3

conn = sqlite3.connect("films-fake-data.db")   
cur = conn.cursor()   

# 1. Order By 按字段排序
cur.execute("SELECT id, title, created_at FROM films ORDER BY created_at").fetchall()

# 2. Desc 降序排序
cur.execute("SELECT id, title, created_at FROM films ORDER BY created_at DESC").fetchall()

# 3. Limit 只取前 n 条数据
cur.execute("SELECT id, title, created_at FROM films ORDER BY created_at DESC LIMIT 5").fetchall()
