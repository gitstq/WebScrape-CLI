# 🌐 WebScrape-CLI

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-orange.svg)
[![Stars](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)

🇨🇳 [简体中文](README.md) | 🇹🇼 [繁體中文](README_zh-TW.md) | 🇺🇸 [English](README_en.md) | 🇯🇵 [日本語](README_ja.md)

### 🕷️ Lightweight Terminal Web Data Extraction Engine

> Zero Dependencies | Multi-Format Export | TUI Interface | Smart Crawler

</div>

---

## 🎉 Introduction

**WebScrape-CLI** is a lightweight web data extraction tool designed for developers. Complete complex web scraping tasks directly through the terminal interface.

### 🔥 Problems We Solve

- 📦 **Heavy Dependencies**: Traditional crawlers require BeautifulSoup, Scrapy, Selenium, and more
- 🔧 **Complex Configuration**: Intricate config files and dependency management are intimidating
- 📊 **Limited Export Formats**: Hard to meet diverse data export needs
- 💻 **Poor UX**: Myriad command-line arguments with high memorization cost

### ✨ Unique Highlights

| Feature | WebScrape-CLI | Traditional Solutions |
|---------|--------------|------------------------|
| Dependencies | **Zero** (Python stdlib only) | 5-20+ packages |
| Installation Size | **< 100KB** | 10-100+ MB |
| Learning Curve | **5 minutes** | 1-3 days |
| Export Formats | **5 formats** | Usually 1-2 |
| Interface | **TUI Interactive** | CLI only |

### 💡 Inspiration

This project draws inspiration from **Scrapling** on GitHub Trending, focusing on lightweight web data extraction scenarios. Implemented using pure Python standard library, perfect for rapid prototyping and simple scraping needs.

---

## ✨ Core Features

### 🕷️ Smart Web Scraping
- ⚡ HTTP/HTTPS protocol support
- 🔄 Automatic retry mechanism for network issues
- 🌐 Proxy pool support with IP rotation
- ⏱️ Configurable request intervals to avoid bans

### 🎯 CSS Selectors
- 📋 Class selector support (`.class`)
- 🏷️ ID selector support (`#id`)
- 📝 Attribute selector support (`[attr=value]`)
- 🏷️ Tag selector support

### 📦 Multi-Format Export
- 📄 **JSON** - Structured data export
- 📊 **CSV** - Tabular data export
- 📑 **XML** - Hierarchical data export
- 🌐 **HTML** - Web report export
- 📝 **Markdown** - Document format export

### 🖥️ TUI Interface
- 🎨 Colorful terminal output
- 📈 Real-time progress bar
- ⌨️ Interactive command input
- 📋 Tabular data display

---

## 🚀 Quick Start

### 📋 Requirements

- 🐍 Python 3.8 or higher
- 🌐 Internet connection (for web scraping)

### 📥 Installation

#### Method 1: pip install (Recommended)

```bash
pip install webscrape-cli
```

#### Method 2: From Source

```bash
git clone https://github.com/gitstq/WebScrape-CLI.git
cd WebScrape-CLI
pip install -e .
```

### 🚀 Quick Usage

#### 1️⃣ Scrape Single Page

```bash
# Basic scrape
webscrape scrape https://example.com

# With selector
webscrape scrape https://example.com -s ".content"

# Save to file
webscrape scrape https://example.com -o result.txt -v
```

#### 2️⃣ Batch Scrape

```bash
# Read URLs from file
webscrape batch urls.txt

# Batch scrape and export CSV
webscrape batch urls.txt -e results.csv --format csv
```

#### 3️⃣ Data Extraction

```bash
# Extract from HTML file
webscrape extract -f page.html -s "div.item"

# Export as JSON
webscrape extract -f page.html -s ".product" -o items.json
```

#### 4️⃣ Interactive Mode

```bash
# Enter interactive interface
webscrape interactive
```

---

## 📖 Detailed Usage Guide

### 🎨 CSS Selector Reference

#### Class Selector (.class)
```bash
webscrape scrape https://example.com -s ".article-title"
```

#### ID Selector (#id)
```bash
webscrape scrape https://example.com -s "#main-content"
```

#### Attribute Selector [attr=value]
```bash
webscrape scrape https://example.com -s "[data-product-id='123']"
```

#### Tag Selector
```bash
webscrape scrape https://example.com -s "div"
webscrape scrape https://example.com -s "p"
webscrape scrape https://example.com -s "a"
```

### 🔧 Advanced Configuration

#### Set Timeout and Retries
```bash
webscrape scrape https://example.com --timeout 60 --retries 5
```

#### Use Proxies
```bash
webscrape scrape https://example.com --proxy http://proxy1.com:8080 http://proxy2.com:8080
```

#### Set Request Delay
```bash
webscrape batch urls.txt --delay 2.0
```

### 📊 Export Format Reference

| Format | Use Case | Extension |
|--------|----------|-----------|
| JSON | API data, structured data | `.json` |
| CSV | Tabular data, statistics | `.csv` |
| XML | Hierarchical data, system integration | `.xml` |
| HTML | Report display, visualization | `.html` |
| Markdown | Documentation, sharing | `.md` |

### 💡 Typical Use Cases

#### Scenario 1: News Article Collection

```bash
# Scrape news titles
webscrape scrape https://news.example.com -s ".news-title" -o titles.txt

# Batch collect multiple pages
echo "https://news.example.com/1" > urls.txt
echo "https://news.example.com/2" >> urls.txt
echo "https://news.example.com/3" >> urls.txt
webscrape batch urls.txt -e news.csv --format csv
```

#### Scenario 2: E-commerce Product Data

```bash
# Extract product info
webscrape scrape https://shop.example.com/product/123 -s ".product-info" -o product.json

# Batch extract product list
webscrape batch products.txt --export all_products.json
```

#### Scenario 3: Technical Documentation Collection

```bash
# Extract documentation content
webscrape scrape https://docs.example.com/guide -o guide.md

# Export as HTML report
webscrape extract -f guide.html -s "pre.code" -o code_snippets.html --format html
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Design Principles

1. **Zero Dependencies**: Python stdlib only, reduce installation burden and compatibility issues
2. **Progressive Complexity**: Start with simple commands, support gradual advanced features
3. **Developer Friendly**: Clear error messages and rich logging output
4. **Out of Box**: No complex configuration, start using immediately

### 🔧 Technical Choices

| Component | Solution | Reason |
|-----------|----------|--------|
| HTTP Request | `urllib` | Python stdlib, no extra install |
| HTML Parsing | Regex + HTMLParser | Lightweight, suitable for simple scenarios |
| TUI | ANSI escape sequences | Cross-platform, no dependencies |
| Data Export | JSON/CSV/XML stdlib | Native support, no dependencies |

### 📅 Roadmap

#### v1.1.0 (Planned)
- [ ] 🔍 XPath selector support
- [ ] 📄 PDF export support
- [ ] 🌐 Automatic encoding detection

#### v1.2.0 (Planned)
- [ ] ⏰ Scheduled tasks
- [ ] 📊 Data statistics analysis
- [ ] 🔗 Link graph generation

#### v1.3.0 (Planned)
- [ ] 🤖 AI smart selector recommendation
- [ ] 📱 Web UI interface
- [ ] ☁️ Cloud crawler cluster

---

## 📦 Packaging & Deployment

### 🐳 Docker Deployment

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir webscrape-cli

ENTRYPOINT ["webscrape"]
CMD ["--help"]
```

### ☸️ Kubernetes Deployment

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: webscrape
spec:
  containers:
  - name: webscrape
    image: webscrape-cli:latest
    args: ["batch", "/data/urls.txt"]
    volumeMounts:
    - name: data
      mountPath: /data
  volumes:
  - name: data
    persistentVolumeClaim:
      claimName: webscrape-data
```

### 🖥️ Windows PowerShell Script

```powershell
# webscrape-wrapper.ps1
param(
    [string]$Url,
    [string]$Selector = "",
    [string]$Output = ""
)

$cmd = "webscrape scrape $Url"
if ($Selector) { $cmd += " -s `"$Selector`"" }
if ($Output) { $cmd += " -o `"$Output`"" }

Invoke-Expression $cmd
```

---

## 🤝 Contributing

### 🐛 Bug Reports

Please report issues via [Issue](https://github.com/gitstq/WebScrape-CLI/issues) with:

- 📌 Problem description
- 💻 Environment info (OS, Python version)
- 📋 Steps to reproduce
- 🎯 Expected behavior

### 🔧 Code Contributions

1. 🍴 Fork this repository
2. 🌿 Create feature branch (`git checkout -b feature/amazing-feature`)
3. ✍️ Commit changes (`git commit -m 'feat: add amazing feature'`)
4. 📤 Push to branch (`git push origin feature/amazing-feature`)
5. 🎉 Create Pull Request

### 📐 Code Standards

- ✅ Follow PEP 8 style guide
- ✅ Add type hints (optional but recommended)
- ✅ Write tests for new features
- ✅ Update relevant documentation

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

```
MIT License

Copyright (c) 2025 WebScrape-CLI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 🙏 Acknowledgments

- 💡 Inspiration: [Scrapling](https://github.com/D4Vinci/Scrapling) - Adaptive Web Scraping Framework
- 🐍 Python Standard Library Documentation
- 💖 All Stars and Contributors

---

<div align="center">

### ⭐ If this project helps you, please give us a Star!

[![Star](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)
[![Fork](https://img.shields.io/github/forks/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/network/members)
[![Issue](https://img.shields.io/github/issues/gitstq/WebScrape-CLI)](https://github.com/gitstq/WebScrape-CLI/issues)

Made with ❤️ by [gitstq](https://github.com/gitstq)

</div>
