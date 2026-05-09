# 基础配置
BOT_NAME = 'demo'
SPIDER_MODULES = ['demo.spiders']
NEWSPIDER_MODULE = 'demo.spiders'

# Redis 连接（本机默认地址和端口）
REDIS_HOST = '127.0.0.1'
REDIS_PORT = 6379
REDIS_ENCODING = 'utf-8'  # 全局Redis编码，避免乱码

# 防封限速（适配天气网政务类网站）
DOWNLOAD_DELAY = 5  # 保守限速，降低风控风险
DEFAULT_REQUEST_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Referer': 'https://www.weather.com.cn/weather/101281601.shtml',
}

# 分布式核心配置
SCHEDULER = "scrapy_redis.scheduler.Scheduler"  # Redis调度器
DUPEFILTER_CLASS = "scrapy_redis.dupefilter.RFPDupeFilter"  # Redis去重
SCHEDULER_PERSIST = True  # 断点续爬
SCHEDULER_QUEUE_CLASS = 'scrapy_redis.queue.PriorityQueue'  # 优先级队列
DUPEFILTER_DEBUG = False  # 关闭默认去重

# 合规/稳定性配置
ROBOTSTXT_OBEY = True  # 遵守robots.txt（政务网站必加）
COOKIES_ENABLED = False  # 禁用Cookie，减少反爬检测
HTTPERROR_ALLOWED_CODES = [403, 404, 500, 502, 503]  # 兼容常见错误码

# 数据存储Pipeline
ITEM_PIPELINES = {
    'demo.pipelines.DemoPipeline': 300,  # 自定义MySQL管道（需自行实现）
    'scrapy_redis.pipelines.RedisPipeline': 400,  # Redis临时存储
}