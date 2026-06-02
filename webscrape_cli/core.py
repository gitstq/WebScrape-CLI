#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🕷️ WebScrape-CLI 核心爬虫引擎
Core Web Scraping Engine
"""

import re
import json
import time
import random
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, field
from urllib.parse import urljoin, urlparse
from html.parser import HTMLParser
import http.client
import ssl
import urllib.request
import urllib.error


@dataclass
class ScrapeConfig:
    """爬虫配置类"""
    timeout: int = 30
    max_retries: int = 3
    retry_delay: float = 1.0
    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    headers: Dict[str, str] = field(default_factory=dict)
    proxies: List[str] = field(default_factory=list)
    delay: float = 0.0
    encoding: str = "utf-8"


@dataclass
class ScrapeResult:
    """爬取结果类"""
    url: str
    status_code: int
    content: str
    title: str = ""
    links: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None


class LinkExtractor(HTMLParser):
    """HTML链接提取器"""
    
    def __init__(self, base_url: str = ""):
        super().__init__()
        self.base_url = base_url
        self.links: List[str] = []
        self.title: str = ""
        self._in_title: bool = False
        self._current_data: str = ""
    
    def handle_starttag(self, tag: str, attrs: List[tuple]) -> None:
        if tag == "a":
            for attr_name, attr_value in attrs:
                if attr_name == "href" and attr_value:
                    full_url = urljoin(self.base_url, attr_value)
                    if full_url not in self.links:
                        self.links.append(full_url)
        elif tag == "title":
            self._in_title = True
            self._current_data = ""
    
    def handle_data(self, data: str) -> None:
        if self._in_title:
            self._current_data += data
    
    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self._in_title:
            self.title = self._current_data.strip()
            self._in_title = False


class ContentExtractor(HTMLParser):
    """HTML内容提取器"""
    
    def __init__(self):
        super().__init__()
        self.text_content: List[str] = []
        self.current_depth: int = 0
        self.ignore_tags: set = {"script", "style", "noscript", "iframe", "head"}
        self.current_tag: str = ""
        self._in_ignore: bool = False
    
    def handle_starttag(self, tag: str, attrs: List[tuple]) -> None:
        self.current_tag = tag
        if tag in self.ignore_tags:
            self._in_ignore = True
        # 保留段落和标题的换行
        elif tag in ["p", "div", "br", "h1", "h2", "h3", "h4", "h5", "h6", "li"]:
            if self.text_content and not self.text_content[-1].endswith("\n"):
                self.text_content.append("\n")
    
    def handle_data(self, data: str) -> None:
        if not self._in_ignore and self.current_tag not in self.ignore_tags:
            text = data.strip()
            if text:
                self.text_content.append(text)
                if self.current_tag in ["p", "div", "li"]:
                    self.text_content.append(" ")
    
    def handle_endtag(self, tag: str) -> None:
        if tag in self.ignore_tags:
            self._in_ignore = False
        self.current_tag = ""
    
    def get_text(self) -> str:
        result = "".join(self.text_content)
        # 清理多余空白
        result = re.sub(r"\n{3,}", "\n\n", result)
        result = re.sub(r" {2,}", " ", result)
        return result.strip()


class CSSSelector:
    """简化的CSS选择器实现"""
    
    @staticmethod
    def select(html: str, selector: str) -> List[str]:
        """根据CSS选择器提取元素"""
        results = []
        
        # 清理HTML
        html_clean = re.sub(r'<!DOCTYPE[^>]*>', '', html, flags=re.IGNORECASE)
        html_clean = re.sub(r'<html[^>]*>', '<html>', html_clean, flags=re.IGNORECASE)
        
        if selector.startswith("."):
            # 类选择器
            class_name = selector[1:]
            pattern = rf'<[^>]+class=["\'][^"\']*{re.escape(class_name)}[^"\']*["\'][^>]*>(.*?)</[^>]+>'
            results = re.findall(pattern, html_clean, re.DOTALL | re.IGNORECASE)
        elif selector.startswith("#"):
            # ID选择器
            elem_id = selector[1:]
            pattern = rf'<[^>]+id=["\']?{re.escape(elem_id)}["\']?[^>]*>(.*?)</[^>]+>'
            match = re.search(pattern, html_clean, re.DOTALL | re.IGNORECASE)
            if match:
                results = [match.group(1)]
        elif selector.startswith("["):
            # 属性选择器
            pattern = rf'<([a-zA-Z][a-zA-Z0-9]*)[^>]*' + re.escape(selector) + r'[^>]*>(.*?)</\1>'
            results = re.findall(pattern, html_clean, re.DOTALL | re.IGNORECASE)
            if results:
                results = [r[1] if isinstance(r, tuple) else r for r in results]
        elif selector.startswith("<"):
            # 标签选择器
            tag_match = re.match(r'<([a-zA-Z][a-zA-Z0-9]*)[^>]*>', selector)
            if tag_match:
                tag = tag_match.group(1)
                pattern = rf'<{tag}[^>]*>(.*?)</{tag}>'
                results = re.findall(pattern, html_clean, re.DOTALL | re.IGNORECASE)
        else:
            # 标签选择器
            pattern = rf'<{selector}[^>]*>(.*?)</{selector}>'
            results = re.findall(pattern, html_clean, re.DOTALL | re.IGNORECASE)
        
        return results


class WebScrapeEngine:
    """网页爬虫引擎"""
    
    def __init__(self, config: Optional[ScrapeConfig] = None):
        self.config = config or ScrapeConfig()
        self._proxy_index: int = 0
    
    def _get_proxy(self) -> Optional[str]:
        """获取下一个代理"""
        if not self.config.proxies:
            return None
        proxy = self.config.proxies[self._proxy_index % len(self.config.proxies)]
        self._proxy_index += 1
        return proxy
    
    def _create_request(self, url: str) -> urllib.request.Request:
        """创建HTTP请求"""
        headers = {
            "User-Agent": self.config.user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
        }
        headers.update(self.config.headers)
        
        request = urllib.request.Request(url, headers=headers)
        return request
    
    def fetch(self, url: str) -> ScrapeResult:
        """抓取单个页面"""
        retry_count = 0
        last_error = None
        
        while retry_count < self.config.max_retries:
            try:
                request = self._create_request(url)
                proxy = self._get_proxy()
                
                opener = urllib.request.build_opener()
                if proxy:
                    opener.add_handler(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
                
                # 忽略SSL证书验证
                ctx = ssl.create_default_context()
                ctx.check_hostname = False
                ctx.verify_mode = ssl.CERT_NONE
                
                response = opener.open(request, timeout=self.config.timeout)
                status_code = response.getcode()
                content = response.read()
                
                # 解码内容
                try:
                    html = content.decode(self.config.encoding)
                except UnicodeDecodeError:
                    html = content.decode("gbk", errors="ignore")
                
                # 提取链接和标题
                parser = LinkExtractor(url)
                parser.feed(html)
                
                result = ScrapeResult(
                    url=url,
                    status_code=status_code,
                    content=html,
                    title=parser.title,
                    links=parser.links
                )
                
                return result
                
            except urllib.error.HTTPError as e:
                last_error = f"HTTP Error: {e.code}"
                retry_count += 1
            except urllib.error.URLError as e:
                last_error = f"URL Error: {e.reason}"
                retry_count += 1
            except Exception as e:
                last_error = f"Error: {str(e)}"
                retry_count += 1
            
            if retry_count < self.config.max_retries:
                time.sleep(self.config.retry_delay * retry_count)
        
        return ScrapeResult(
            url=url,
            status_code=0,
            content="",
            error=last_error
        )
    
    def extract_text(self, html: str) -> str:
        """提取纯文本内容"""
        extractor = ContentExtractor()
        extractor.feed(html)
        return extractor.get_text()
    
    def select(self, html: str, selector: str) -> List[str]:
        """使用CSS选择器提取内容"""
        return CSSSelector.select(html, selector)
    
    def extract_structured(self, html: str, selectors: Dict[str, str]) -> Dict[str, Any]:
        """提取结构化数据"""
        result = {}
        for key, selector in selectors.items():
            elements = self.select(html, selector)
            result[key] = elements if len(elements) > 1 else (elements[0] if elements else "")
        return result
    
    def scrape_multiple(self, urls: List[str], progress_callback=None) -> List[ScrapeResult]:
        """批量抓取多个页面"""
        results = []
        total = len(urls)
        
        for idx, url in enumerate(urls):
            result = self.fetch(url)
            results.append(result)
            
            if progress_callback:
                progress_callback(idx + 1, total)
            
            if self.config.delay > 0 and idx < total - 1:
                time.sleep(self.config.delay)
        
        return results
