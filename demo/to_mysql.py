import json
import redis
import pymysql
from pymysql import Error

# ====================== 配置信息（你只需要改这里）======================
MYSQL_HOST = "localhost"
MYSQL_USER = "root"
MYSQL_PASSWORD = "123456"  # 改成你的 MySQL 密码
MYSQL_DB = "dangdang_spider"
MYSQL_TABLE = "products"

# Redis 配置（不用改）
REDIS_KEY = "dangdang:items"

# =====================================================================

# 连接 Redis
r = redis.Redis(host="127.0.0.1", port=6379, db=0)

# 连接 MySQL
try:
    conn = pymysql.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        charset="utf8mb4"
    )
    cursor = conn.cursor()
    print("✅ MySQL 连接成功")

except Error as e:
    print("❌ MySQL 连接失败：", e)
    exit()

# 创建数据库
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DB} CHARACTER SET utf8mb4")
cursor.execute(f"USE {MYSQL_DB}")

# 创建表
create_table_sql = f"""
CREATE TABLE IF NOT EXISTS {MYSQL_TABLE} (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(1024),
    price VARCHAR(50),
    original_price VARCHAR(50),
    discount VARCHAR(50),
    recommend VARCHAR(1024),
    comment VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
"""
cursor.execute(create_table_sql)
print("✅ 数据表创建成功")

# 从 Redis 读取数据并插入 MySQL
items = r.lrange(REDIS_KEY, 0, -1)
count = 0

for item in items:
    try:
        data = json.loads(item)
        title = data.get("title", "")
        jg = data.get("jg", "")
        yj = data.get("yj", "")
        zk = data.get("zk", "")
        jj = data.get("jj", "")
        pl = data.get("pl", "")

        sql = f"""
        INSERT INTO {MYSQL_TABLE} 
        (title, price, original_price, discount, recommend, comment)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (title, jg, yj, zk, jj, pl))
        count += 1

    except Exception as e:
        print("⚠️ 插入失败：", e)

conn.commit()
print(f"✅ 全部导入完成！共导入 {count} 条数据到 MySQL")

cursor.close()
conn.close()