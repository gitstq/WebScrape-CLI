# 🌐 WebScrape-CLI

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-orange.svg)
[![Stars](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)

🇨🇳 [简体中文](README.md) | 🇹🇼 [繁體中文](README_zh-TW.md) | 🇺🇸 [English](README_en.md) | 🇯🇵 [日本語](README_ja.md)

### 🕷️ 輕量級終端網頁數據提取引擎

> 零依賴設計 | 多格式導出 | TUI互動界面 | 智慧爬蟲

</div>

---

## 🎉 專案介紹

**WebScrape-CLI** 是一款專為開發者設計的輕量級網頁數據提取工具，透過終端介面即可完成複雜的網頁數據抓取任務。

### 🔥 解決的使用者痛點

- 📦 **需要安裝大量依賴**：傳統爬蟲框架需要安裝 BeautifulSoup、Scrapy、Selenium 等多個庫
- 🔧 **配置複雜難以上手**：複雜的配置文件和依賴管理讓人望而卻步
- 📊 **導出格式單一**：難以滿足不同場景下的數據導出需求
- 💻 **缺乏友好介面**：命令行參數繁多，記憶成本高

### ✨ 自研差異化亮點

| 特性 | WebScrape-CLI | 傳統方案 |
|------|--------------|---------|
| 依賴數量 | **零依賴**（僅Python標準庫） | 5-20+ 個依賴包 |
| 安裝大小 | **< 100KB** | 10-100+ MB |
| 學習曲線 | **5分鐘上手** | 1-3天學習 |
| 導出格式 | **5種格式** | 通常1-2種 |
| 介面體驗 | **TUI互動** | 純命令行 |

### 💡 靈感來源

本專案參考了 GitHub Trending 上的 **Scrapling** 專案，專注於輕量化場景下的網頁數據提取需求，採用純 Python 標準庫實現，適合快速原型開發和簡單爬蟲場景。

---

## ✨ 核心特性

### 🕷️ 智慧網頁抓取
- ⚡ 支援 HTTP/HTTPS 協定的網頁抓取
- 🔄 自動重試機制，智慧應對網路波動
- 🌐 代理池支援，輪詢切換 IP
- ⏱️ 可配置請求間隔，避免被封禁

### 🎯 CSS 選擇器
- 📋 支援 `.class` 類選擇器
- 🏷️ 支援 `#id` ID 選擇器  
- 📝 支援 `[attr=value]` 屬性選擇器
- 🏷️ 支援 `tag` 標籤選擇器

### 📦 多格式數據導出
- 📄 **JSON** - 結構化數據導出
- 📊 **CSV** - 表格數據導出
- 📑 **XML** - 層級數據導出
- 🌐 **HTML** - 網頁報告導出
- 📝 **Markdown** - 文檔格式導出

### 🖥️ TUI 互動介面
- 🎨 彩色終端輸出
- 📈 即時進度條顯示
- ⌨️ 互動式命令輸入
- 📋 表格化數據展示

---

## 🚀 快速開始

### 📋 環境要求

- 🐍 Python 3.8 或更高版本
- 🌐 網路連接（用於抓取網頁）

### 📥 安裝方式

#### 方式一：pip 安裝（推薦）

```bash
pip install webscrape-cli
```

#### 方式二：從原始碼安裝

```bash
git clone https://github.com/gitstq/WebScrape-CLI.git
cd WebScrape-CLI
pip install -e .
```

### 🚀 快速使用

#### 1️⃣ 抓取單個網頁

```bash
# 基本抓取
webscrape scrape https://example.com

# 帶選擇器抓取
webscrape scrape https://example.com -s ".content"

# 保存到文件
webscrape scrape https://example.com -o result.txt -v
```

#### 2️⃣ 批量抓取

```bash
# 從文件讀取URL列表
webscrape batch urls.txt

# 批量抓取並導出CSV
webscrape batch urls.txt -e results.csv --format csv
```

#### 3️⃣ 數據提取

```bash
# 從HTML文件提取數據
webscrape extract -f page.html -s "div.item"

# 導出為JSON
webscrape extract -f page.html -s ".product" -o items.json
```

#### 4️⃣ 互動模式

```bash
# 進入互動式介面
webscrape interactive
```

---

## 📖 詳細使用指南

### 🎨 CSS 選擇器詳解

#### 類選擇器 (.class)
```bash
webscrape scrape https://example.com -s ".article-title"
```

#### ID 選擇器 (#id)
```bash
webscrape scrape https://example.com -s "#main-content"
```

#### 屬性選擇器 [attr=value]
```bash
webscrape scrape https://example.com -s "[data-product-id='123']"
```

#### 標籤選擇器
```bash
webscrape scrape https://example.com -s "div"
webscrape scrape https://example.com -s "p"
webscrape scrape https://example.com -s "a"
```

### 🔧 高級配置

#### 設置超時和重試
```bash
webscrape scrape https://example.com --timeout 60 --retries 5
```

#### 使用代理
```bash
webscrape scrape https://example.com --proxy http://proxy1.com:8080 http://proxy2.com:8080
```

#### 設置請求間隔
```bash
webscrape batch urls.txt --delay 2.0
```

### 📊 導出格式說明

| 格式 | 適用場景 | 文件擴展名 |
|------|---------|-----------|
| JSON | API數據、結構化數據 | `.json` |
| CSV | 表格數據、統計分析 | `.csv` |
| XML | 層級數據、系統集成 | `.xml` |
| HTML | 報告展示、數據可視化 | `.html` |
| Markdown | 文檔編寫、團隊共享 | `.md` |

### 💡 典型使用場景

#### 場景一：新聞文章採集

```bash
# 抓取新聞標題
webscrape scrape https://news.example.com -s ".news-title" -o titles.txt

# 批量採集多個頁面
echo "https://news.example.com/1" > urls.txt
echo "https://news.example.com/2" >> urls.txt
echo "https://news.example.com/3" >> urls.txt
webscrape batch urls.txt -e news.csv --format csv
```

#### 場景二：電商商品數據

```bash
# 提取商品信息
webscrape scrape https://shop.example.com/product/123 -s ".product-info" -o product.json

# 批量提取商品列表
webscrape batch products.txt --export all_products.json
```

#### 場景三：技術文檔收集

```bash
# 提取文檔內容
webscrape scrape https://docs.example.com/guide -o guide.md

# 導出為HTML報告
webscrape extract -f guide.html -s "pre.code" -o code_snippets.html --format html
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 設計理念

1. **零依賴原則**：僅使用 Python 標準庫，減少安裝負擔和環境相容問題
2. **漸進式複雜度**：從簡單命令開始，支援逐步深入的高級功能
3. **開發者友好**：清晰的錯誤提示和豐富的日誌輸出
4. **開箱即用**：無需複雜配置，立即開始使用

### 🔧 技術選型

| 組件 | 技術方案 | 選型原因 |
|------|---------|---------|
| 網路請求 | `urllib` | Python 標準庫，無需額外安裝 |
| HTML 解析 | 正則表達式 + HTMLParser | 輕量高效，適合簡單場景 |
| TUI | ANSI 轉義序列 | 跨平台支援，無需依賴 |
| 數據導出 | JSON/CSV/XML 標準庫 | 原生支援，無依賴 |

### 📅 後續迭代計劃

#### v1.1.0（規劃中）
- [ ] 🔍 XPath 選擇器支援
- [ ] 📄 PDF 導出支援
- [ ] 🌐 自動化檢測網頁編碼

#### v1.2.0（規劃中）
- [ ] ⏰ 定時任務功能
- [ ] 📊 數據統計分析
- [ ] 🔗 連結圖譜生成

#### v1.3.0（規劃中）
- [ ] 🤖 AI 智慧選擇器推薦
- [ ] 📱 Web UI 介面
- [ ] ☁️ 雲端爬蟲集群

---

## 📦 打包與部署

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

### 🖥️ Windows PowerShell 腳本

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

## 🤝 貢獻指南

### 🐛 Bug 反饋

歡迎透過 [Issue](https://github.com/gitstq/WebScrape-CLI/issues) 反饋問題，請包含：

- 📌 問題描述
- 💻 環境資訊（作業系統、Python 版本）
- 📋 重現步驟
- 🎯 預期行為

### 🔧 程式碼貢獻

1. 🍴 Fork 本倉庫
2. 🌿 創建特性分支 (`git checkout -b feature/amazing-feature`)
3. ✍️ 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 📤 推送至分支 (`git push origin feature/amazing-feature`)
5. 🎉 創建 Pull Request

### 📐 程式碼規範

- ✅ 使用 PEP 8 程式碼規範
- ✅ 添加型別註解（可選但推薦）
- ✅ 為新功能編寫測試用例
- ✅ 更新相關文檔

---

## 📄 開源協議

本專案採用 [MIT License](LICENSE) 開源協議。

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

## 🙏 致謝

- 💡 靈感來源：[Scrapling](https://github.com/D4Vinci/Scrapling) - 自適應 Web 爬蟲框架
- 🐍 Python 標準庫文檔
- 💖 所有 Star 和 Contributor

---

<div align="center">

### ⭐ 如果這個專案對您有幫助，請給我們一個 Star！

[![Star](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)
[![Fork](https://img.shields.io/github/forks/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/network/members)
[![Issue](https://img.shields.io/github/issues/gitstq/WebScrape-CLI)](https://github.com/gitstq/WebScrape-CLI/issues)

Made with ❤️ by [gitstq](https://github.com/gitstq)

</div>
