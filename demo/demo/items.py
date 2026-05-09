# 定义结构化数据字段，替代直接yield字典（更规范）
import scrapy

class WeatherItem(scrapy.Item):
    # 天气事件核心字段
    event_time = scrapy.Field()  # 事件发布时间
    event_title = scrapy.Field()  # 事件标题
    event_url = scrapy.Field()  # 事件详情链接
    event_content = scrapy.Field()  # 事件详情
    crawl_time = scrapy.Field()  # 采集时间（自动生成）