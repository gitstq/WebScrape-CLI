#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🧪 WebScrape-CLI 测试用例
Unit Tests
"""

import unittest
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from webscrape_cli.core import WebScrapeEngine, ScrapeConfig, CSSSelector, ContentExtractor
from webscrape_cli.exporter import DataExporter


class TestWebScrapeEngine(unittest.TestCase):
    """爬虫引擎测试"""
    
    def test_config_defaults(self):
        """测试默认配置"""
        config = ScrapeConfig()
        self.assertEqual(config.timeout, 30)
        self.assertEqual(config.max_retries, 3)
        self.assertEqual(config.user_agent, "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    def test_config_custom(self):
        """测试自定义配置"""
        config = ScrapeConfig(
            timeout=60,
            max_retries=5,
            proxies=["http://proxy1.com", "http://proxy2.com"]
        )
        self.assertEqual(config.timeout, 60)
        self.assertEqual(config.max_retries, 5)
        self.assertEqual(len(config.proxies), 2)
    
    def test_engine_init(self):
        """测试引擎初始化"""
        engine = WebScrapeEngine()
        self.assertIsNotNone(engine.config)
        self.assertIsInstance(engine.config, ScrapeConfig)


class TestCSSSelector(unittest.TestCase):
    """CSS选择器测试"""
    
    def test_class_selector(self):
        """测试类选择器"""
        html = '<div class="content"><p class="text">Hello</p></div>'
        results = CSSSelector.select(html, ".text")
        self.assertEqual(len(results), 1)
        self.assertIn("Hello", results[0])
    
    def test_id_selector(self):
        """测试ID选择器"""
        html = '<div><p id="main">Main Content</p></div>'
        results = CSSSelector.select(html, "#main")
        self.assertEqual(len(results), 1)
        self.assertIn("Main Content", results[0])
    
    def test_tag_selector(self):
        """测试标签选择器"""
        html = '<div><p>First</p><p>Second</p></div>'
        results = CSSSelector.select(html, "p")
        self.assertEqual(len(results), 2)
    
    def test_empty_selector(self):
        """测试空HTML"""
        results = CSSSelector.select("", ".text")
        self.assertEqual(len(results), 0)


class TestContentExtractor(unittest.TestCase):
    """内容提取器测试"""
    
    def test_extract_text(self):
        """测试文本提取"""
        html = '<html><head><title>Test</title></head><body><p>Hello World</p></body></html>'
        extractor = ContentExtractor()
        extractor.feed(html)
        text = extractor.get_text()
        self.assertIn("Hello World", text)
        self.assertNotIn("head", text.lower())
    
    def test_extract_with_script(self):
        """测试忽略脚本标签"""
        html = '<body><p>Visible</p><script>Hidden</script></body>'
        extractor = ContentExtractor()
        extractor.feed(html)
        text = extractor.get_text()
        self.assertIn("Visible", text)
        self.assertNotIn("Hidden", text)
    
    def test_preserve_paragraphs(self):
        """测试保留段落"""
        html = '<p>First paragraph</p><p>Second paragraph</p>'
        extractor = ContentExtractor()
        extractor.feed(html)
        text = extractor.get_text()
        self.assertIn("First paragraph", text)
        self.assertIn("Second paragraph", text)


class TestDataExporter(unittest.TestCase):
    """数据导出器测试"""
    
    def setUp(self):
        """设置测试环境"""
        self.test_data = [
            {"name": "Alice", "age": 30},
            {"name": "Bob", "age": 25}
        ]
        self.test_dir = Path(__file__).parent.parent / "test_output"
        self.test_dir.mkdir(exist_ok=True)
    
    def test_export_json(self):
        """测试JSON导出"""
        output_file = str(self.test_dir / "test_output.json")
        result = DataExporter.to_json(self.test_data, output_file)
        self.assertTrue(result)
        self.assertTrue(Path(output_file).exists())
    
    def test_export_csv(self):
        """测试CSV导出"""
        output_file = str(self.test_dir / "test_output.csv")
        result = DataExporter.to_csv(self.test_data, output_file)
        self.assertTrue(result)
        self.assertTrue(Path(output_file).exists())
    
    def test_export_markdown(self):
        """测试Markdown导出"""
        output_file = str(self.test_dir / "test_output.md")
        result = DataExporter.to_markdown(self.test_data, output_file, "Test Report")
        self.assertTrue(result)
        self.assertTrue(Path(output_file).exists())
    
    def test_export_html(self):
        """测试HTML导出"""
        output_file = str(self.test_dir / "test_output.html")
        result = DataExporter.to_html(self.test_data, output_file, "Test Report")
        self.assertTrue(result)
        self.assertTrue(Path(output_file).exists())
    
    def test_export_xml(self):
        """测试XML导出"""
        output_file = str(self.test_dir / "test_output.xml")
        result = DataExporter.to_xml(self.test_data, output_file)
        self.assertTrue(result)
        self.assertTrue(Path(output_file).exists())
    
    def test_generic_export(self):
        """测试通用导出接口"""
        output_file = str(self.test_dir / "test_generic.json")
        result = DataExporter.export(self.test_data, output_file, "json")
        self.assertTrue(result)
    
    def tearDown(self):
        """清理测试文件"""
        import shutil
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)


class TestScrapeIntegration(unittest.TestCase):
    """集成测试"""
    
    def test_engine_full_flow(self):
        """测试完整抓取流程"""
        engine = WebScrapeEngine()
        
        # 使用 httpbin.org 测试
        # 注意：这个测试需要网络连接
        
        # 模拟HTML内容测试
        html = '''
        <html>
            <head><title>Test Page</title></head>
            <body>
                <div class="content">
                    <h1>Welcome</h1>
                    <p>This is a test paragraph.</p>
                    <a href="https://example.com">Link</a>
                </div>
            </body>
        </html>
        '''
        
        # 提取标题
        from webscrape_cli.core import LinkExtractor
        parser = LinkExtractor("https://example.com")
        parser.feed(html)
        
        self.assertEqual(parser.title, "Test Page")
        self.assertEqual(len(parser.links), 1)
        
        # 提取纯文本
        text = engine.extract_text(html)
        self.assertIn("Welcome", text)
        self.assertIn("test paragraph", text)
        
        # CSS选择器测试
        results = engine.select(html, ".content")
        self.assertGreater(len(results), 0)


def run_tests():
    """运行测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestWebScrapeEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestCSSSelector))
    suite.addTests(loader.loadTestsFromTestCase(TestContentExtractor))
    suite.addTests(loader.loadTestsFromTestCase(TestDataExporter))
    suite.addTests(loader.loadTestsFromTestCase(TestScrapeIntegration))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
