import unittest
from pathlib import Path
from src.utils import get_filename_from_url, get_safe_path

class TestUtils(unittest.TestCase):
    def test_get_filename_from_url(self):
        self.assertEqual(get_filename_from_url("http://example.com/foo/bar.html"), "foo_bar.html")
        self.assertEqual(get_filename_from_url("http://example.com/"), "index.html")
        
    def test_get_safe_path(self):
        base_dir = Path("/tmp")
        url = "http://example.com/foo/bar.html"
        path = get_safe_path(base_dir, url)
        
        # Expected: /tmp/example.com/foo/bar.html
        # Note: on windows it handles separators
        self.assertTrue(str(path).endswith("bar.html"))
        self.assertIn("example.com", str(path))
        self.assertIn("foo", str(path))
        
    def test_get_safe_path_index(self):
        base_dir = Path("/tmp")
        url = "http://example.com/foo/"
        path = get_safe_path(base_dir, url)
        self.assertTrue(str(path).endswith("index.html"))

if __name__ == '__main__':
    unittest.main()
