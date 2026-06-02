#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🖥️ WebScrape-CLI 终端用户界面
Terminal User Interface
"""

import sys
import os
from typing import Optional, List, Dict, Any
from dataclasses import dataclass


@dataclass
class TUIColors:
    """TUI颜色常量"""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    
    # 前景色
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # 亮色
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # 背景色
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


class TUIProgressBar:
    """进度条组件"""
    
    def __init__(self, width: int = 40):
        self.width = width
        self.current = 0
        self.total = 100
    
    def update(self, current: int, total: int) -> None:
        """更新进度"""
        self.current = current
        self.total = total
        self.render()
    
    def render(self) -> None:
        """渲染进度条"""
        if self.total <= 0:
            return
        
        percent = min(100, int(100 * self.current / self.total))
        filled = int(self.width * self.current / self.total)
        bar = "█" * filled + "░" * (self.width - filled)
        
        # 使用ANSI转义序列覆盖当前行
        sys.stdout.write(f"\r{TUIColors.CYAN}[{bar}]{TUIColors.RESET} {percent}% ({self.current}/{self.total})")
        sys.stdout.flush()
        
        if self.current >= self.total:
            sys.stdout.write("\n")
    
    def clear(self) -> None:
        """清除进度条"""
        sys.stdout.write("\r" + " " * (self.width + 50) + "\r")
        sys.stdout.flush()


class TUIComponent:
    """TUI组件基类"""
    
    @staticmethod
    def clear_screen() -> None:
        """清除屏幕"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def header(title: str, subtitle: str = "") -> None:
        """显示标题"""
        width = 60
        border = "═" * width
        
        print(f"\n{TUIColors.BRIGHT_CYAN}{border}{TUIColors.RESET}")
        print(f"{TUIColors.BRIGHT_CYAN}║{TUIColors.RESET}{TUIColors.BOLD}{title.center(width)}{TUIColors.RESET}{TUIColors.BRIGHT_CYAN}║{TUIColors.RESET}")
        if subtitle:
            print(f"{TUIColors.BRIGHT_CYAN}║{TUIColors.RESET}{subtitle.center(width)}{TUIColors.BRIGHT_CYAN}║{TUIColors.RESET}")
        print(f"{TUIColors.BRIGHT_CYAN}{border}{TUIColors.RESET}\n")
    
    @staticmethod
    def success(message: str) -> None:
        """显示成功消息"""
        print(f"{TUIColors.GREEN}✓ {message}{TUIColors.RESET}")
    
    @staticmethod
    def error(message: str) -> None:
        """显示错误消息"""
        print(f"{TUIColors.RED}✗ {message}{TUIColors.RESET}")
    
    @staticmethod
    def warning(message: str) -> None:
        """显示警告消息"""
        print(f"{TUIColors.YELLOW}⚠ {message}{TUIColors.RESET}")
    
    @staticmethod
    def info(message: str) -> None:
        """显示信息消息"""
        print(f"{TUIColors.CYAN}ℹ {message}{TUIColors.RESET}")
    
    @staticmethod
    def section(title: str) -> None:
        """显示章节标题"""
        print(f"\n{TUIColors.BOLD}{TUIColors.BLUE}━━━ {title} ━━━{TUIColors.RESET}\n")
    
    @staticmethod
    def key_value(key: str, value: str) -> None:
        """显示键值对"""
        print(f"  {TUIColors.CYAN}{key}:{TUIColors.RESET} {value}")
    
    @staticmethod
    def table(headers: List[str], rows: List[List[str]]) -> None:
        """显示表格"""
        if not headers or not rows:
            return
        
        # 计算列宽
        col_widths = [len(h) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    col_widths[i] = max(col_widths[i], len(str(cell)))
        
        # 打印表头
        header_line = "│"
        for i, h in enumerate(headers):
            header_line += f" {h.ljust(col_widths[i])} │"
        print(header_line)
        
        # 打印分隔线
        separator = "├" + "┼".join("─" * (w + 2) for w in col_widths) + "┤"
        print(separator.replace("┼", "┼".join(["─"] * len(col_widths))))
        
        # 打印数据行
        for row in rows:
            row_line = "│"
            for i, cell in enumerate(row):
                if i < len(col_widths):
                    row_line += f" {str(cell)[:col_widths[i]].ljust(col_widths[i])} │"
            print(row_line)
    
    @staticmethod
    def list_items(items: List[str], numbered: bool = False) -> None:
        """显示列表"""
        for i, item in enumerate(items):
            if numbered:
                print(f"  {TUIColors.CYAN}{i+1}.{TUIColors.RESET} {item}")
            else:
                print(f"  {TUIColors.CYAN}•{TUIColors.RESET} {item}")
    
    @staticmethod
    def confirm(message: str) -> bool:
        """确认提示"""
        while True:
            response = input(f"{TUIColors.YELLOW}{message} (y/n): {TUIColors.RESET}").strip().lower()
            if response in ['y', 'yes', '是', '1']:
                return True
            elif response in ['n', 'no', '否', '0']:
                return False
            else:
                print(f"{TUIColors.RED}请输入 y 或 n{TUIColors.RESET}")
    
    @staticmethod
    def input_text(prompt: str, default: str = "") -> str:
        """文本输入"""
        if default:
            response = input(f"{TUIColors.CYAN}{prompt}{TUIColors.RESET} [{default}]: ").strip()
            return response if response else default
        else:
            return input(f"{TUIColors.CYAN}{prompt}: {TUIColors.RESET}").strip()
    
    @staticmethod
    def spinner(message: str = "加载中") -> 'Spinner':
        """创建旋转器"""
        return Spinner(message)


class Spinner:
    """加载旋转器"""
    
    FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    
    def __init__(self, message: str = "加载中"):
        self.message = message
        self.running = False
        self.frame_index = 0
    
    def start(self) -> None:
        """启动旋转器"""
        self.running = True
        self._spin()
    
    def stop(self) -> None:
        """停止旋转器"""
        self.running = False
        sys.stdout.write("\r" + " " * (len(self.message) + 10) + "\r")
        sys.stdout.flush()
    
    def _spin(self) -> None:
        """旋转动画"""
        if self.running:
            frame = self.FRAMES[self.frame_index % len(self.FRAMES)]
            sys.stdout.write(f"\r{TUIColors.CYAN}{frame}{TUIColors.RESET} {self.message}")
            sys.stdout.flush()
            self.frame_index += 1


class TUIManager:
    """TUI管理器"""
    
    def __init__(self):
        self.colors = TUIColors()
        self.component = TUIComponent()
    
    def show_banner(self) -> None:
        """显示横幅"""
        banner = f"""
{TUIColors.BRIGHT_CYAN}
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║   {TUIColors.RESET}   🕷️  WebScrape-CLI v1.0.0  {TUIColors.BRIGHT_CYAN}                        ║
    ║   {TUIColors.RESET}   轻量级终端网页数据提取引擎  {TUIColors.BRIGHT_CYAN}                  ║
    ║   {TUIColors.RESET}   Lightweight Web Data Extraction Engine  {TUIColors.BRIGHT_CYAN}    ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
{TUIColors.RESET}
"""
        print(banner)
    
    def show_help(self) -> None:
        """显示帮助信息"""
        self.component.section("使用帮助")
        
        commands = [
            ("scrape <url>", "抓取单个URL"),
            ("scrape <url> --select <css>", "使用CSS选择器抓取"),
            ("batch <file>", "批量抓取URL列表文件"),
            ("export <format>", "导出数据 (json/csv/xml/html/md)"),
            ("config", "查看/修改配置"),
            ("help", "显示帮助信息"),
            ("exit", "退出程序"),
        ]
        
        print(f"{'命令':<25} {'说明':<40}")
        print("-" * 65)
        for cmd, desc in commands:
            print(f"{self.colors.CYAN}{cmd:<25}{self.colors.RESET} {desc}")
        
        self.component.section("CSS选择器示例")
        examples = [
            (".class-name", "按类名选择"),
            ("#element-id", "按ID选择"),
            ("div", "按标签名选择"),
            ("[attr=value]", "按属性选择"),
        ]
        for sel, desc in examples:
            print(f"  {self.colors.GREEN}{sel:<20}{self.colors.RESET} {desc}")
        
        print()
