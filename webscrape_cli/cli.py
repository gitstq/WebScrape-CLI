#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 WebScrape-CLI 命令行入口
Command Line Interface Entry Point
"""

import sys
import os
import argparse
import json
from pathlib import Path
from typing import Optional, List

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from webscrape_cli.core import WebScrapeEngine, ScrapeConfig, ScrapeResult
from webscrape_cli.exporter import DataExporter
from webscrape_cli.tui import TUIManager, TUIProgressBar


class WebScrapeCLI:
    """WebScrape命令行工具"""
    
    def __init__(self):
        self.tui = TUIManager()
        self.exporter = DataExporter()
        self.engine: Optional[WebScrapeEngine] = None
        self.last_result: Optional[ScrapeResult] = None
        self.last_results: List[ScrapeResult] = []
    
    def _create_engine(self, args: argparse.Namespace) -> WebScrapeEngine:
        """创建爬虫引擎"""
        config = ScrapeConfig(
            timeout=args.timeout if hasattr(args, 'timeout') else 30,
            max_retries=args.retries if hasattr(args, 'retries') else 3,
            user_agent=args.user_agent if hasattr(args, 'user_agent') else None,
            proxies=args.proxy if hasattr(args, 'proxy') else [],
            delay=args.delay if hasattr(args, 'delay') else 0,
        )
        return WebScrapeEngine(config)
    
    def cmd_scrape(self, args: argparse.Namespace) -> int:
        """抓取单个URL"""
        self.engine = self._create_engine(args)
        
        self.tui.tui.component.info(f"正在抓取: {args.url}")
        
        result = self.engine.fetch(args.url)
        self.last_result = result
        
        if result.error:
            self.tui.tui.component.error(f"抓取失败: {result.error}")
            return 1
        
        self.tui.tui.component.success(f"抓取成功! 状态码: {result.status_code}")
        self.tui.tui.component.key_value("标题", result.title or "无")
        self.tui.tui.component.key_value("链接数", str(len(result.links)))
        
        if args.verbose:
            print(f"\n{self.tui.colors.BOLD}--- 内容预览 ---{self.tui.colors.RESET}")
            text = self.engine.extract_text(result.content)
            print(text[:2000] + "..." if len(text) > 2000 else text)
        
        if args.output:
            if args.select:
                elements = self.engine.select(result.content, args.select)
                self.tui.tui.component.info(f"提取到 {len(elements)} 个元素")
                for i, elem in enumerate(elements[:10]):
                    print(f"\n{self.tui.colors.CYAN}[{i+1}]{self.tui.colors.RESET}")
                    print(elem[:500] + "..." if len(elem) > 500 else elem)
            else:
                text = self.engine.extract_text(result.content)
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(text)
                self.tui.tui.component.success(f"已保存到: {args.output}")
        
        return 0
    
    def cmd_batch(self, args: argparse.Namespace) -> int:
        """批量抓取"""
        self.engine = self._create_engine(args)
        
        # 读取URL列表
        urls = []
        if args.file:
            with open(args.file, 'r', encoding='utf-8') as f:
                urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        else:
            urls = args.urls
        
        if not urls:
            self.tui.tui.component.error("未提供任何URL")
            return 1
        
        self.tui.tui.component.info(f"开始批量抓取 {len(urls)} 个URL...")
        
        # 批量抓取
        results = []
        progress = TUIProgressBar()
        
        def on_progress(current: int, total: int):
            progress.update(current, total)
        
        results = self.engine.scrape_multiple(urls, on_progress)
        self.last_results = results
        
        # 统计
        success = sum(1 for r in results if not r.error)
        failed = len(results) - success
        
        print(f"\n{self.tui.colors.BOLD}抓取完成!{self.tui.colors.RESET}")
        print(f"  {self.tui.colors.GREEN}成功: {success}{self.tui.colors.RESET}")
        print(f"  {self.tui.colors.RED}失败: {failed}{self.tui.colors.RESET}")
        
        # 导出结果
        if args.export:
            export_data = []
            for r in results:
                export_data.append({
                    "url": r.url,
                    "status_code": r.status_code,
                    "title": r.title,
                    "links_count": len(r.links),
                    "error": r.error or "",
                })
            
            self.exporter.export(export_data, args.export, args.format)
            self.tui.tui.component.success(f"已导出到: {args.export}")
        
        return 0
    
    def cmd_extract(self, args: argparse.Namespace) -> int:
        """提取结构化数据"""
        if not self.last_result and not args.file:
            self.tui.tui.component.error("请先抓取页面或提供HTML文件")
            return 1
        
        if args.file:
            with open(args.file, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            content = self.last_result.content
        
        engine = self.engine or WebScrapeEngine()
        
        if args.selector:
            elements = engine.select(content, args.selector)
            self.tui.tui.component.info(f"提取到 {len(elements)} 个元素")
            
            if args.output:
                self.exporter.export(elements, args.output, args.format)
                self.tui.tui.component.success(f"已导出到: {args.output}")
            else:
                for i, elem in enumerate(elements[:20]):
                    print(f"\n{self.tui.colors.CYAN}[{i+1}]{self.tui.colors.RESET}")
                    print(elem[:500] + "..." if len(elem) > 500 else elem)
        else:
            text = engine.extract_text(content)
            print(text[:3000] + "..." if len(text) > 3000 else text)
        
        return 0
    
    def cmd_interactive(self, args: argparse.Namespace) -> int:
        """交互模式"""
        self.tui.show_banner()
        
        print(f"{self.tui.colors.DIM}输入 'help' 查看帮助，'exit' 退出{self.tui.colors.RESET}\n")
        
        while True:
            try:
                cmd = input(f"{self.tui.colors.CYAN}webscrape>{self.tui.colors.RESET} ").strip()
                
                if not cmd:
                    continue
                
                if cmd in ['exit', 'quit', 'q']:
                    print(f"{self.tui.colors.YELLOW}再见! 👋{self.tui.colors.RESET}")
                    break
                
                if cmd == 'help':
                    self.tui.show_help()
                    continue
                
                # 简单命令解析
                parts = cmd.split()
                if parts[0] == 'scrape' and len(parts) >= 2:
                    url = parts[1]
                    # 简单的参数解析
                    argparse_ns = argparse.Namespace(
                        url=url,
                        select=None,
                        output=None,
                        verbose=False,
                        timeout=30,
                        retries=3,
                        delay=0,
                        proxy=[],
                    )
                    self.cmd_scrape(argparse_ns)
                elif parts[0] == 'export' and len(parts) >= 2:
                    fmt = parts[1]
                    data = [{"url": r.url, "title": r.title} for r in self.last_results] if self.last_results else []
                    if self.last_result:
                        data = {
                            "url": self.last_result.url,
                            "title": self.last_result.title,
                            "links": self.last_result.links,
                        }
                    self.exporter.export(data, f"output.{fmt}", fmt)
                    self.tui.tui.component.success(f"已导出到: output.{fmt}")
                else:
                    self.tui.tui.component.warning(f"未知命令: {cmd}")
                    self.tui.tui.component.info("输入 'help' 查看帮助")
            
            except KeyboardInterrupt:
                print(f"\n{self.tui.colors.YELLOW}使用 'exit' 命令退出{self.tui.colors.RESET}")
            except EOFError:
                break
        
        return 0


def main():
    """主入口函数"""
    parser = argparse.ArgumentParser(
        description="🕷️ WebScrape-CLI - 轻量级终端网页数据提取引擎",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s scrape https://example.com
  %(prog)s scrape https://example.com -s ".content" -o result.txt
  %(prog)s batch urls.txt --export results.csv --format csv
  %(prog)s extract -f page.html -s "div.item"
  %(prog)s interactive

更多信息请访问: https://github.com/gitstq/WebScrape-CLI
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # scrape 命令
    scrape_parser = subparsers.add_parser('scrape', help='抓取单个URL')
    scrape_parser.add_argument('url', help='目标URL')
    scrape_parser.add_argument('-s', '--select', help='CSS选择器')
    scrape_parser.add_argument('-o', '--output', help='输出文件')
    scrape_parser.add_argument('-v', '--verbose', action='store_true', help='显示详细内容')
    scrape_parser.add_argument('--timeout', type=int, default=30, help='请求超时(秒)')
    scrape_parser.add_argument('--retries', type=int, default=3, help='重试次数')
    scrape_parser.add_argument('--delay', type=float, default=0, help='请求间隔(秒)')
    scrape_parser.add_argument('--proxy', nargs='*', help='代理列表')
    scrape_parser.add_argument('--user-agent', help='User-Agent')
    scrape_parser.set_defaults(func=lambda args: cli.cmd_scrape(args))
    
    # batch 命令
    batch_parser = subparsers.add_parser('batch', help='批量抓取URL')
    batch_parser.add_argument('urls', nargs='*', help='URL列表')
    batch_parser.add_argument('-f', '--file', help='URL列表文件')
    batch_parser.add_argument('-e', '--export', help='导出文件')
    batch_parser.add_argument('--format', default='json', choices=['json', 'csv', 'xml', 'html', 'md'], help='导出格式')
    batch_parser.add_argument('--timeout', type=int, default=30, help='请求超时(秒)')
    batch_parser.add_argument('--retries', type=int, default=3, help='重试次数')
    batch_parser.add_argument('--delay', type=float, default=1.0, help='请求间隔(秒)')
    batch_parser.add_argument('--proxy', nargs='*', help='代理列表')
    batch_parser.set_defaults(func=lambda args: cli.cmd_batch(args))
    
    # extract 命令
    extract_parser = subparsers.add_parser('extract', help='提取数据')
    extract_parser.add_argument('-f', '--file', help='HTML文件')
    extract_parser.add_argument('-s', '--selector', help='CSS选择器')
    extract_parser.add_argument('-o', '--output', help='输出文件')
    extract_parser.add_argument('--format', default='json', choices=['json', 'csv', 'xml', 'html', 'md'], help='导出格式')
    extract_parser.set_defaults(func=lambda args: cli.cmd_extract(args))
    
    # interactive 命令
    interactive_parser = subparsers.add_parser('interactive', help='交互模式')
    interactive_parser.set_defaults(func=lambda args: cli.cmd_interactive(args))
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 0
    
    cli = WebScrapeCLI()
    
    try:
        return args.func(args)
    except Exception as e:
        cli.tui.tui.component.error(f"执行出错: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
