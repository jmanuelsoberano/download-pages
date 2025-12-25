import unittest
from src.parser import Parser
from pathlib import Path

class TestParser(unittest.TestCase):
    def setUp(self):
        self.parser = Parser()

    def test_extract_links(self):
        html = """
        <html>
            <body>
                <a href="page1.html">Page 1</a>
                <a href="/page2.html">Page 2</a>
                <a href="http://example.com/page3">Page 3</a>
                <a href="#section">Anchor</a>
            </body>
        </html>
        """
        base_url = "http://example.com/index.html"
        links = self.parser.extract_links(html, base_url)
        
        expected = {
            "http://example.com/page1.html",
            "http://example.com/page2.html",
            "http://example.com/page3"
        }
        self.assertEqual(links, expected)

    def test_rewrite_links(self):
        html = '<html><a href="page2.html">Link</a></html>'
        current_url = "http://example.com/index.html"
        
        # Mock resolver: just return a dummy path
        def mock_resolver(base, url):
            if url.endswith("index.html"):
                return Path("base/index.html")
            return Path("base/page2.html")
            
        rewritten = self.parser.rewrite_links(html, current_url, mock_resolver)
        self.assertIn('href="page2.html"', rewritten) # relative path from base/index.html to base/page2.html is page2.html

    def test_rewrite_links_deep(self):
        html = '<html><a href="../page3.html">Link</a></html>'
        current_url = "http://example.com/foo/bar.html"
        
        # Mock resolver
        def mock_resolver(base, url):
            if "bar.html" in url: return Path("base/foo/bar.html")
            if "page3.html" in url: return Path("base/page3.html")
            return Path("base/unknown")
            
        rewritten = self.parser.rewrite_links(html, current_url, mock_resolver)
        # relative from base/foo/ to base/page3.html should be ../page3.html
        self.assertIn('href="../page3.html"', rewritten)
        
    def test_extract_assets(self):
        html = """
        <html>
            <img src="img.png">
            <script src="js/script.js"></script>
            <link rel="stylesheet" href="css/style.css">
            <a href="page.html">Link</a>
        </html>
        """
        base_url = "http://example.com/index.html"
        assets = self.parser.extract_assets(html, base_url)
        
        expected = {
            "http://example.com/img.png",
            "http://example.com/js/script.js",
            "http://example.com/css/style.css"
        }
        self.assertEqual(assets, expected)
        
    def test_rewrite_assets(self):
        html = '<img src="img.png">'
        current_url = "http://example.com/index.html"
        def mock_resolver(base, url): return Path("base/img.png")
        rewritten = self.parser.rewrite_links(html, current_url, mock_resolver)
        self.assertIn('src="img.png"', rewritten)

if __name__ == '__main__':
    unittest.main()
