-- 1. 建表

CREATE TABLE films (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title        TEXT,
    language     TEXT,
    release_date TEXT,
    created_at   TEXT
);

-- 2. 插入数据
INSERT INTO films (title, language, release_date, created_at) 
VALUES ('肖申克的救赎', '英语', '1994-09-23', datetime('now'));

-- 3-1. 查询数据
SELECT * FROM films;

-- 3-2.  条件查询
INSERT INTO films (title, language, release_date, created_at)
VALUES ('千与千寻', '日语', '2001-07-20', datetime('now'));

INSERT INTO films (title, language, release_date, created_at)
VALUES ('让子弹飞', '汉语', '2010-12-16', datetime('now'));

SELECT * FROM films WHERE language = '日语';

-- 4. 删除数据
DELETE FROM films WHERE id = 2;

-- 5. 修改数据
UPDATE films SET language = '普通话' WHERE id = 3;

-- 6. 删除整张表
DROP TABLE films;