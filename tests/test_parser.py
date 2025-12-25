import unittest
from src.parser import Parser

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

if __name__ == '__main__':
    unittest.main()
