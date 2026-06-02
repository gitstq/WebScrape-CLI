# 🌐 WebScrape-CLI

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-orange.svg)
[![Stars](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)

🇨🇳 [简体中文](README.md) | 🇹🇼 [繁體中文](README_zh-TW.md) | 🇺🇸 [English](README_en.md) | 🇯🇵 [日本語](README_ja.md)

### 🕷️ 轻量级终端网页数据提取引擎

> 零依赖设计 | 多格式导出 | TUI交互界面 | 智能爬虫

</div>

---

## 🎉 项目介绍

**WebScrape-CLI** 是一款专为开发者设计的轻量级网页数据提取工具，通过终端界面即可完成复杂的网页数据抓取任务。

### 🔥 解决的用户痛点

- 📦 **需要安装大量依赖**：传统爬虫框架需要安装 BeautifulSoup、Scrapy、Selenium 等多个库
- 🔧 **配置复杂难以上手**：复杂的配置文件和依赖管理让人望而却步
- 📊 **导出格式单一**：难以满足不同场景下的数据导出需求
- 💻 **缺乏友好界面**：命令行参数繁多，记忆成本高

### ✨ 自研差异化亮点

| 特性 | WebScrape-CLI | 传统方案 |
|------|--------------|---------|
| 依赖数量 | **零依赖**（仅Python标准库） | 5-20+ 个依赖包 |
| 安装大小 | **< 100KB** | 10-100+ MB |
| 学习曲线 | **5分钟上手** | 1-3天学习 |
| 导出格式 | **5种格式** | 通常1-2种 |
| 界面体验 | **TUI交互** | 纯命令行 |

### 💡 灵感来源

本项目参考了 GitHub Trending 上的 **Scrapling** 项目，专注于轻量化场景下的网页数据提取需求，采用纯 Python 标准库实现，适合快速原型开发和简单爬虫场景。

---

## ✨ 核心特性

### 🕷️ 智能网页抓取
- ⚡ 支持 HTTP/HTTPS 协议的网页抓取
- 🔄 自动重试机制，智能应对网络波动
- 🌐 代理池支持，轮询切换 IP
- ⏱️ 可配置请求间隔，避免被封禁

### 🎯 CSS 选择器
- 📋 支持 `.class` 类选择器
- 🏷️ 支持 `#id` ID 选择器  
- 📝 支持 `[attr=value]` 属性选择器
- 🏷️ 支持 `tag` 标签选择器

### 📦 多格式数据导出
- 📄 **JSON** - 结构化数据导出
- 📊 **CSV** - 表格数据导出
- 📑 **XML** - 层级数据导出
- 🌐 **HTML** - 网页报告导出
- 📝 **Markdown** - 文档格式导出

### 🖥️ TUI 交互界面
- 🎨 彩色终端输出
- 📈 实时进度条显示
- ⌨️ 交互式命令输入
- 📋 表格化数据展示

---

## 🚀 快速开始

### 📋 环境要求

- 🐍 Python 3.8 或更高版本
- 🌐 网络连接（用于抓取网页）

### 📥 安装方式

#### 方式一：pip 安装（推荐）

```bash
pip install webscrape-cli
```

#### 方式二：从源码安装

```bash
git clone https://github.com/gitstq/WebScrape-CLI.git
cd WebScrape-CLI
pip install -e .
```

### 🚀 快速使用

#### 1️⃣ 抓取单个网页

```bash
# 基本抓取
webscrape scrape https://example.com

# 带选择器抓取
webscrape scrape https://example.com -s ".content"

# 保存到文件
webscrape scrape https://example.com -o result.txt -v
```

#### 2️⃣ 批量抓取

```bash
# 从文件读取URL列表
webscrape batch urls.txt

# 批量抓取并导出CSV
webscrape batch urls.txt -e results.csv --format csv
```

#### 3️⃣ 数据提取

```bash
# 从HTML文件提取数据
webscrape extract -f page.html -s "div.item"

# 导出为JSON
webscrape extract -f page.html -s ".product" -o items.json
```

#### 4️⃣ 交互模式

```bash
# 进入交互式界面
webscrape interactive
```

---

## 📖 详细使用指南

### 🎨 CSS 选择器详解

#### 类选择器 (.class)
```bash
webscrape scrape https://example.com -s ".article-title"
```

#### ID 选择器 (#id)
```bash
webscrape scrape https://example.com -s "#main-content"
```

#### 属性选择器 [attr=value]
```bash
webscrape scrape https://example.com -s "[data-product-id='123']"
```

#### 标签选择器
```bash
webscrape scrape https://example.com -s "div"
webscrape scrape https://example.com -s "p"
webscrape scrape https://example.com -s "a"
```

### 🔧 高级配置

#### 设置超时和重试
```bash
webscrape scrape https://example.com --timeout 60 --retries 5
```

#### 使用代理
```bash
webscrape scrape https://example.com --proxy http://proxy1.com:8080 http://proxy2.com:8080
```

#### 设置请求间隔
```bash
webscrape batch urls.txt --delay 2.0
```

### 📊 导出格式说明

| 格式 | 适用场景 | 文件扩展名 |
|------|---------|-----------|
| JSON | API数据、结构化数据 | `.json` |
| CSV | 表格数据、统计分析 | `.csv` |
| XML | 层级数据、系统集成 | `.xml` |
| HTML | 报告展示、数据可视化 | `.html` |
| Markdown | 文档编写、团队共享 | `.md` |

### 💡 典型使用场景

#### 场景一：新闻文章采集

```bash
# 抓取新闻标题
webscrape scrape https://news.example.com -s ".news-title" -o titles.txt

# 批量采集多个页面
echo "https://news.example.com/1" > urls.txt
echo "https://news.example.com/2" >> urls.txt
echo "https://news.example.com/3" >> urls.txt
webscrape batch urls.txt -e news.csv --format csv
```

#### 场景二：电商商品数据

```bash
# 提取商品信息
webscrape scrape https://shop.example.com/product/123 -s ".product-info" -o product.json

# 批量提取商品列表
webscrape batch products.txt --export all_products.json
```

#### 场景三：技术文档收集

```bash
# 提取文档内容
webscrape scrape https://docs.example.com/guide -o guide.md

# 导出为HTML报告
webscrape extract -f guide.html -s "pre.code" -o code_snippets.html --format html
```

---

## 💡 设计思路与迭代规划

### 🏗️ 设计理念

1. **零依赖原则**：仅使用 Python 标准库，减少安装负担和环境兼容问题
2. **渐进式复杂度**：从简单命令开始，支持逐步深入的高级功能
3. **开发者友好**：清晰的错误提示和丰富的日志输出
4. **开箱即用**：无需复杂配置，立即开始使用

### 🔧 技术选型

| 组件 | 技术方案 | 选型原因 |
|------|---------|---------|
| 网络请求 | `urllib` | Python 标准库，无需额外安装 |
| HTML 解析 | 正则表达式 + HTMLParser | 轻量高效，适合简单场景 |
| TUI | ANSI 转义序列 | 跨平台支持，无需依赖 |
| 数据导出 | JSON/CSV/XML 标准库 | 原生支持，无依赖 |

### 📅 后续迭代计划

#### v1.1.0 (规划中)
- [ ] 🔍 XPath 选择器支持
- [ ] 📄 PDF 导出支持
- [ ] 🌐 自动化检测网页编码

#### v1.2.0 (规划中)
- [ ] ⏰ 定时任务功能
- [ ] 📊 数据统计分析
- [ ] 🔗 链接图谱生成

#### v1.3.0 (规划中)
- [ ] 🤖 AI 智能选择器推荐
- [ ] 📱 Web UI 界面
- [ ] ☁️ 云端爬虫集群

---

## 📦 打包与部署

### 🐳 Docker 部署

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir webscrape-cli

ENTRYPOINT ["webscrape"]
CMD ["--help"]
```

### ☸️ Kubernetes 部署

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

### 🖥️ Windows PowerShell 脚本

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

## 🤝 贡献指南

### 🐛 Bug 反馈

欢迎通过 [Issue](https://github.com/gitstq/WebScrape-CLI/issues) 反馈问题，请包含：

- 📌 问题描述
- 💻 环境信息（操作系统、Python 版本）
- 📋 复现步骤
- 🎯 预期行为

### 🔧 代码贡献

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/amazing-feature`)
3. ✍️ 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 📤 推送到分支 (`git push origin feature/amazing-feature`)
5. 🎉 创建 Pull Request

### 📐 代码规范

- ✅ 使用 PEP 8 代码规范
- ✅ 添加类型注解（可选但推荐）
- ✅ 为新功能编写测试用例
- ✅ 更新相关文档

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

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

## 🙏 致谢

- 💡 灵感来源：[Scrapling](https://github.com/D4Vinci/Scrapling) - 自适应 Web 爬虫框架
- 🐍 Python 标准库文档
- 💖 所有 Star 和 Contributor

---

<div align="center">

### ⭐ 如果这个项目对您有帮助，请给我们一个 Star！

[![Star](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)
[![Fork](https://img.shields.io/github/forks/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/network/members)
[![Issue](https://img.shields.io/github/issues/gitstq/WebScrape-CLI)](https://github.com/gitstq/WebScrape-CLI/issues)

Made with ❤️ by [gitstq](https://github.com/gitstq)

</div>
