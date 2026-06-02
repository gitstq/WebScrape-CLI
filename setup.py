#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WebScrape-CLI 安装配置
Setup Configuration
"""

from setuptools import setup, find_packages
from pathlib import Path

# 读取README
readme_file = Path(__file__).parent / "README.md"
long_description = ""
if readme_file.exists():
    long_description = readme_file.read_text(encoding="utf-8")

setup(
    name="webscrape-cli",
    version="1.0.0",
    description="🕷️ WebScrape-CLI - Lightweight Terminal Web Data Extraction Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="gitstq",
    author_email="gitstq@github.com",
    url="https://github.com/gitstq/WebScrape-CLI",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
    entry_points={
        "console_scripts": [
            "webscrape=webscrape_cli.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Utilities",
    ],
    keywords="web-scraping web-extraction cli data-mining python terminal crawler spider",
    license="MIT",
)
