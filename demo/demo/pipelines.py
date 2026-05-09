# 支持Redis/MySQL/CSV多存储方式，按需启用
import pymysql
import time
from scrapy_redis.pipelines import RedisPipeline

class DemoPipeline:
    """自定义MySQL存储管道"""
    def __init__(self):
        # 数据库连接（单机测试配置）
        self.conn = pymysql.connect(
            host='127.0.0.1',
            port=3306,
            user='root',
            password='123456',
            db='weather_db',
            charset='utf8mb4'
        )
        self.cursor = self.conn.cursor()

    def process_item(self, item, spider):
        # 补全采集时间
        item['crawl_time'] = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
        # 插入数据库
        sql = """
        INSERT INTO weather_events (event_time, event_title, event_url, event_content, crawl_time)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE event_content = %s
        """
        try:
            self.cursor.execute(sql, (
                item['event_time'], item['event_title'], item['event_url'],
                item['event_content'], item['crawl_time'], item['event_content']
            ))
            self.conn.commit()
        except Exception as e:
            spider.logger.error(f"MySQL存储失败：{e}")
            self.conn.rollback()
        return item

    def close_spider(self, spider):
        """爬虫结束关闭连接"""
        self.cursor.close()
        self.conn.close()

# 复用Scrapy-Redis的RedisPipeline，无需修改
