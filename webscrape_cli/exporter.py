#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📦 WebScrape-CLI 数据导出器
Data Exporter Module
"""

import json
import csv
import xml.etree.ElementTree as ET
from typing import Dict, List, Any, Optional
from pathlib import Path
from datetime import datetime


class DataExporter:
    """数据导出器"""
    
    @staticmethod
    def to_json(data: Any, file_path: str, indent: int = 2) -> bool:
        """导出为JSON格式"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=indent)
            return True
        except Exception as e:
            print(f"JSON导出失败: {e}")
            return False
    
    @staticmethod
    def to_csv(data: List[Dict], file_path: str, fieldnames: Optional[List[str]] = None) -> bool:
        """导出为CSV格式"""
        try:
            if not data:
                return False
            
            if fieldnames is None:
                fieldnames = list(data[0].keys()) if data else []
            
            with open(file_path, 'w', encoding='utf-8-sig', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            return True
        except Exception as e:
            print(f"CSV导出失败: {e}")
            return False
    
    @staticmethod
    def to_xml(data: Any, file_path: str, root_name: str = "data") -> bool:
        """导出为XML格式"""
        try:
            def dict_to_xml(parent: ET.Element, data: Any) -> None:
                if isinstance(data, dict):
                    for key, value in data.items():
                        child = ET.SubElement(parent, str(key))
                        dict_to_xml(child, value)
                elif isinstance(data, list):
                    for idx, item in enumerate(data):
                        child = ET.SubElement(parent, "item")
                        child.set("index", str(idx))
                        dict_to_xml(child, item)
                else:
                    parent.text = str(data) if data is not None else ""
            
            root = ET.Element(root_name)
            root.set("generated", datetime.now().isoformat())
            
            if isinstance(data, list):
                for idx, item in enumerate(data):
                    item_elem = ET.SubElement(root, "record")
                    item_elem.set("index", str(idx))
                    dict_to_xml(item_elem, item)
            else:
                dict_to_xml(root, data)
            
            tree = ET.ElementTree(root)
            tree.write(file_path, encoding='utf-8', xml_declaration=True)
            return True
        except Exception as e:
            print(f"XML导出失败: {e}")
            return False
    
    @staticmethod
    def to_markdown(data: List[Dict], file_path: str, title: str = "数据报告") -> bool:
        """导出为Markdown格式"""
        try:
            lines = [
                f"# {title}",
                "",
                f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                "",
                "---",
                ""
            ]
            
            if isinstance(data, list) and data:
                # 添加表格标题行
                headers = list(data[0].keys())
                lines.append("| " + " | ".join(headers) + " |")
                lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
                
                # 添加数据行
                for item in data:
                    row = [str(item.get(h, "")) for h in headers]
                    lines.append("| " + " | ".join(row) + " |")
                    lines.append("")
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write("\n".join(lines))
            return True
        except Exception as e:
            print(f"Markdown导出失败: {e}")
            return False
    
    @staticmethod
    def to_html(data: List[Dict], file_path: str, title: str = "数据报告") -> bool:
        """导出为HTML格式"""
        try:
            html_parts = [
                "<!DOCTYPE html>",
                "<html lang='zh-CN'>",
                "<head>",
                f"<meta charset='UTF-8'>",
                f"<title>{title}</title>",
                "<style>",
                "body { font-family: Arial, sans-serif; margin: 20px; }",
                "table { border-collapse: collapse; width: 100%; }",
                "th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }",
                "th { background-color: #4CAF50; color: white; }",
                "tr:nth-child(even) { background-color: #f2f2f2; }",
                ".timestamp { color: #666; font-size: 0.9em; }",
                "</style>",
                "</head>",
                "<body>",
                f"<h1>{title}</h1>",
                f"<p class='timestamp'>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>",
                ""
            ]
            
            if isinstance(data, list) and data:
                headers = list(data[0].keys())
                html_parts.append("<table>")
                html_parts.append("<thead><tr>")
                for h in headers:
                    html_parts.append(f"<th>{h}</th>")
                html_parts.append("</tr></thead>")
                html_parts.append("<tbody>")
                
                for item in data:
                    html_parts.append("<tr>")
                    for h in headers:
                        value = item.get(h, "")
                        html_parts.append(f"<td>{value}</td>")
                    html_parts.append("</tr>")
                
                html_parts.append("</tbody>")
                html_parts.append("</table>")
            
            html_parts.extend([
                "</body>",
                "</html>"
            ])
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write("\n".join(html_parts))
            return True
        except Exception as e:
            print(f"HTML导出失败: {e}")
            return False
    
    @classmethod
    def export(cls, data: Any, file_path: str, format: str = "json") -> bool:
        """通用导出接口"""
        format = format.lower()
        
        exporters = {
            "json": cls.to_json,
            "csv": cls.to_csv,
            "xml": cls.to_xml,
            "md": cls.to_markdown,
            "markdown": cls.to_markdown,
            "html": cls.to_html,
        }
        
        if format not in exporters:
            print(f"不支持的格式: {format}")
            return False
        
        return exporters[format](data, file_path)
