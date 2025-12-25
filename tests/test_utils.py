import unittest
from pathlib import Path
from src.utils import get_filename_from_url, get_safe_path

class TestUtils(unittest.TestCase):
    def test_get_filename_from_url(self):
        self.assertEqual(get_filename_from_url("http://example.com/foo/bar.html"), "foo_bar.html")
        self.assertEqual(get_filename_from_url("http://example.com/"), "index.html")
        
    def test_get_safe_path(self):
        base_dir = Path("/tmp")
        url = "http://example.com/page.html"
        path = get_safe_path(base_dir, url)
        self.assertTrue(str(path).startswith(str(base_dir)))
        self.assertTrue(path.suffix == ".html")

if __name__ == '__main__':
    unittest.main()
