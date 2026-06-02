#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🕷️ WebScrape-CLI - 轻量级终端网页数据提取引擎
Lightweight Terminal Web Data Extraction Engine

Author: gitstq
License: MIT
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__email__ = "gitstq@github.com"

from .core import WebScrapeEngine
from .exporter import DataExporter
from .tui import TUIManager

__all__ = [
    "WebScrapeEngine",
    "DataExporter", 
    "TUIManager",
    "__version__",
]
