# 🌐 WebScrape-CLI

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows%20|%20macOS%20|%20Linux-orange.svg)
[![Stars](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)

🇨🇳 [简体中文](README.md) | 🇹🇼 [繁體中文](README_zh-TW.md) | 🇺🇸 [English](README_en.md) | 🇯🇵 [日本語](README_ja.md)

### 🕷️ 軽量级ターミナルWebデータ抽出エンジン

> ゼロ依存設計 | マルチフォーマット出力 | TUIインターフェース | スマートクローラー

</div>

---

## 🎉 プロジェクト紹介

**WebScrape-CLI** は、開発者向けに設計された軽量级Webデータ抽出ツールです。ターミナルインターフェースを通じて複雑なWebデータスクレイピングタスクを完了できます。

### 🔥 解決する課題

- 📦 **大量依存関係のインストールが必要**：従来のクローラーにはBeautifulSoup、Scrapy、Seleniumなどの複数ライブラリが必要
- 🔧 **複雑な設定で扱いにくい**：複雑な設定ファイルと依存関係管理が障碍になる
- 📊 **出力形式が単一**：異なるシナリオのデータ出力ニーズを満たしにくい
- 💻 **使いやすいインターフェースが欠けている**： командライン引数が多く、記憶コストが高い

### ✨ 自社開発の差別化ポイント

| 機能 | WebScrape-CLI | 従来のソリューション |
|------|--------------|------------------------|
| 依存関係数 | **ゼロ**（Python標準ライブラリのみ） | 5〜20+ パッケージ |
| インストールサイズ | **< 100KB** | 10〜100+ MB |
| 学習曲線 | **5分でデビュー** | 1〜3日 |
| 出力フォーマット | **5種類** | 通常1〜2種類 |
| インターフェース | **TUI対話型** | CLIのみ |

### 💡 インスピレーション源

本作はGitHub Trendingの**Scrapling**プロジェクトを参考に、軽量级シナリオでのWebデータ抽出ニーズに特化しています。純粋なPython標準ライブラリで実装され、高速プロトタイプ開発とシンプルなスクレイピングシナリオに適しています。

---

## ✨ コア機能

### 🕷️ スマートWebスクレイピング
- ⚡ HTTP/HTTPSプロトコルサポート
- 🔄 自動リトライメカニズムでネットワーク問題に対応
- 🌐 プロキシプールサポート、IPローテーション
- ⏱️ 設定可能なリクエスト間隔でブロックを回避

### 🎯 CSSセレクター
- 📋 クラスセレクターサポート（`.class`）
- 🏷️ IDセレクターサポート（`#id`）
- 📝 属性セレクターサポート（`[attr=value]`）
- 🏷️ タグセレクターサポート

### 📦 マルチフォーマットデータ出力
- 📄 **JSON** - 構造化データ出力
- 📊 **CSV** - 表形式データ出力
- 📑 **XML** - 階層データ出力
- 🌐 **HTML** - Webレポート出力
- 📝 **Markdown** - ドキュメント形式出力

### 🖥️ TUIインターフェース
- 🎨 カラフルなターミナル出力
- 📈 リアルタイム進捗バー
- ⌨️ 対話型コマンド入力
- 📋 表形式データ表示

---

## 🚀 クイックスタート

### 📋 環境要件

- 🐍 Python 3.8 以上
- 🌐 ネットワーク接続（Webスクレイピング用）

### 📥 インストール

#### 方法1：pipインストール（推奨）

```bash
pip install webscrape-cli
```

#### 方法2：ソースからインストール

```bash
git clone https://github.com/gitstq/WebScrape-CLI.git
cd WebScrape-CLI
pip install -e .
```

### 🚀 クイック使用法

#### 1️⃣ 单一ページのスクレイピング

```bash
# 基本スクレイピング
webscrape scrape https://example.com

# セレクター付き
webscrape scrape https://example.com -s ".content"

# ファイルに保存
webscrape scrape https://example.com -o result.txt -v
```

#### 2️⃣ バッチスクレイピング

```bash
# ファイルからURLリストを読取
webscrape batch urls.txt

# バッチスクレイピングしてCSV出力
webscrape batch urls.txt -e results.csv --format csv
```

#### 3️⃣ データ抽出

```bash
# HTMLファイルから抽出
webscrape extract -f page.html -s "div.item"

# JSONとして出力
webscrape extract -f page.html -s ".product" -o items.json
```

#### 4️⃣ 対話モード

```bash
# 対話型インターフェースを開始
webscrape interactive
```

---

## 📖 詳細な使用方法

### 🎨 CSSセレクター詳解

#### クラスセレクター（.class）
```bash
webscrape scrape https://example.com -s ".article-title"
```

#### IDセレクター（#id）
```bash
webscrape scrape https://example.com -s "#main-content"
```

#### 属性セレクター [attr=value]
```bash
webscrape scrape https://example.com -s "[data-product-id='123']"
```

#### タグセレクター
```bash
webscrape scrape https://example.com -s "div"
webscrape scrape https://example.com -s "p"
webscrape scrape https://example.com -s "a"
```

### 🔧 上級設定

#### タイムアウトとリトライの設定
```bash
webscrape scrape https://example.com --timeout 60 --retries 5
```

#### プロキシの使用
```bash
webscrape scrape https://example.com --proxy http://proxy1.com:8080 http://proxy2.com:8080
```

#### リクエスト間隔の設定
```bash
webscrape batch urls.txt --delay 2.0
```

### 📊 出力フォーマット説明

| フォーマット | 適用シナリオ | ファイル拡張子 |
|------|---------|-----------|
| JSON | APIデータ、構造化データ | `.json` |
| CSV | 表形式データ、統計分析 | `.csv` |
| XML | 階層データ、システム統合 | `.xml` |
| HTML | レポート表示、データ可視化 | `.html` |
| Markdown | ドキュメント作成、チーム共有 | `.md` |

### 💡 典型的な使用シナリオ

#### シナリオ1：ニュース記事の収集

```bash
# ニュースタイトルをスクレイピング
webscrape scrape https://news.example.com -s ".news-title" -o titles.txt

# 複数のページをバッチ収集
echo "https://news.example.com/1" > urls.txt
echo "https://news.example.com/2" >> urls.txt
echo "https://news.example.com/3" >> urls.txt
webscrape batch urls.txt -e news.csv --format csv
```

#### シナリオ2：EC商品データ

```bash
# 商品情報を抽出
webscrape scrape https://shop.example.com/product/123 -s ".product-info" -o product.json

# 商品リストをバッチ抽出
webscrape batch products.txt --export all_products.json
```

#### シナリオ3：技術ドキュメントの収集

```bash
# ドキュメント内容を抽出
webscrape scrape https://docs.example.com/guide -o guide.md

# HTMLレポートとして出力
webscrape extract -f guide.html -s "pre.code" -o code_snippets.html --format html
```

---

## 💡 設計思想とロードマップ

### 🏗️ 設計理念

1. **ゼロ依存の原則**：Python標準家人的のみを使用して、インストール負担と環境互換性の問題を解決
2. **プログレッシブな複雑さ**：シンプルなコマンドから始めて、少しずつ高度な機能をサポート
3. **開発者に優しい**：明確なエラーメッセージと豊富なログ出力
4. **箱から出してすぐ**：複雑な設定不要ですぐに使える

### 🔧 技術選択

| コンポーネント | 技術ソリューション | 選択理由 |
|-----------|----------|--------|
| HTTPリクエスト | `urllib` | Python標準ライブラリ、追加インストール不要 |
| HTML解析 | 正規表現 + HTMLParser | 軽量で効率的、シンプルなシナリオに適合 |
| TUI | ANSIエスケープシーケンス | クロスプラットフォームサポート、依存関係不要 |
| データ出力 | JSON/CSV/XML標準ライブラリ | ネイティブサポート、依存関係なし |

### 📅 今後のロードマップ

#### v1.1.0（計画中）
- [ ] 🔍 XPathセレクターサポート
- [ ] 📄 PDF出力サポート
- [ ] 🌐 自動エンコーディング検出

#### v1.2.0（計画中）
- [ ] ⏰ スケジュールタスク機能
- [ ] 📊 データ統計分析
- [ ] 🔗 リンクグラフ生成

#### v1.3.0（計画中）
- [ ] 🤖 AIスマートセレクター推奨
- [ ] 📱 Web UIインターフェース
- [ ] ☁️ クラウドクローラー集群

---

## 📦 パッケージングとデプロイ

### 🐳 Dockerデプロイ

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir webscrape-cli

ENTRYPOINT ["webscrape"]
CMD ["--help"]
```

### ☸️ Kubernetesデプロイ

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

### 🖥️ Windows PowerShellスクリプト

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

## 🤝 コントリビューションガイド

### 🐛 バグ報告

[Issue](https://github.com/gitstq/WebScrape-CLI/issues)を通じて問題を報告してください：

- 📌 問題の説明
- 💻 環境情報（OS、Pythonバージョン）
- 📋 再現手順
- 🎯 期待される動作

### 🔧 コードコントリビューション

1. 🍴 このリポジトリをFork
2. 🌿 フィーチャーブランチを作成（`git checkout -b feature/amazing-feature`）
3. ✍️ 変更をコミット（`git commit -m 'feat: add amazing feature'`）
4. 📤 ブランチにプッシュ（`git push origin feature/amazing-feature`）
5. 🎉 Pull Requestを作成

### 📐 コーディングスタンダード

- ✅ PEP 8スタイルガイドに従う
- ✅ 型ヒントを追加（オプションだが推奨）
- ✅ 新機能にはテストを書く
- ✅ 関連するドキュメントを更新

---

## 📄 ライセンス

このプロジェクトは[MIT License](LICENSE)でライセンスされています。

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

## 🙏 謝辞

- 💡 インスピレーション源：[Scrapling](https://github.com/D4Vinci/Scrapling) - アダプティブWebスクレイピングフレームワーク
- 🐍 Python標準ライブラリドキュメント
- 💖 すべてのStarとContributor

---

<div align="center">

### ⭐ このプロジェクトが役立った場合は、Starをください！

[![Star](https://img.shields.io/github/stars/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/stargazers)
[![Fork](https://img.shields.io/github/forks/gitstq/WebScrape-CLI?style=social)](https://github.com/gitstq/WebScrape-CLI/network/members)
[![Issue](https://img.shields.io/github/issues/gitstq/WebScrape-CLI)](https://github.com/gitstq/WebScrape-CLI/issues)

Made with ❤️ by [gitstq](https://github.com/gitstq)

</div>
