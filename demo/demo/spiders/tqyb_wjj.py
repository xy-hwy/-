import scrapy
from scrapy_redis.spiders import RedisSpider
from demo.items import WeatherItem  # 导入数据模型
from datetime import datetime  # 直接导入 datetime 类

class TqybSpider(RedisSpider):
    """
    天气网重大天气事件分布式爬虫
    功能：合规采集天气网公开的重大天气事件数据，支持自动翻页、断点续爬
    """
    # 1. 命名统一（与文件名 tqyb_wjj.py 语义一致）
    name = 'tqyb1'  # 爬虫唯一标识（启动命令用这个）
    redis_key = 'tqyb:start_urls'  # Redis起始URL队列键名
    allowed_domains = ['weather.com.cn']  # 限制爬取域名，提升安全性

    def parse(self, response):
        """
        核心解析函数：提取当前页天气事件数据 + 处理翻页逻辑
        :param response: 页面响应对象
        :return: 结构化WeatherItem / 下一页请求
        """
        # ========== 第一步：提取当前页天气事件数据 ==========
        # 修正XPath：补全全局匹配符 //，定位所有天气事件容器
        for dl in response.xpath('//div[@class="content_l"]/dl'):
            item = WeatherItem()

            #先进入 <dd> 节点，再取子元素
            item['event_time'] = dl.xpath('./dd/h3/span/text()').extract_first(default='').strip()
            item['event_title'] = dl.xpath('./dd/h3/a[@target="_blank"]/text()').extract_first(default='').strip()
            item['event_url'] = dl.xpath('./dd/h3/a[@target="_blank"]/@href').extract_first(default='').strip()
            item['event_content'] = dl.xpath('./dd/p/text()').extract_first(default='').strip()
            item['crawl_time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # 补充采集时间

            yield item



        # 修正XPath：补全// + 修正引号 + 提取下一页链接
        next_href = response.xpath('//div[@class="fanye"]//a[contains(text(),"下一页")]/@href').extract_first(default='')

        # 空值判断：仅当有下一页链接时发起请求
        if next_href:
            # 拼接完整URL（解决相对路径问题）
            next_url = response.urljoin(next_href)
            # 发起下一页请求，复用parse函数解析
            yield scrapy.Request(
                url=next_url,
                callback=self.parse,
                meta={'download_timeout': 10},  # 超时保护（10秒）
                dont_filter=True  # 允许重复请求（避免翻页链接被去重）
            )