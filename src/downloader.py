import requests
from pathlib import Path
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class Downloader:
    def __init__(self, headers: Optional[dict] = None):
        self.session = requests.Session()
        self.session.headers.update(headers or {
            'User-Agent': 'Mozilla/5.0 (compatible; WebSpider/1.0)'
        })

    def fetch(self, url: str) -> Optional[requests.Response]:
        """Fetch a URL and return the response object."""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            logger.error(f"Failed to fetch {url}: {e}")
            return None

    def save_content(self, content: bytes, path: Path):
        """Save bytes content to a file."""
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, 'wb') as f:
                f.write(content)
            logger.info(f"Saved: {path}")
        except OSError as e:
            logger.error(f"Failed to save {path}: {e}")
