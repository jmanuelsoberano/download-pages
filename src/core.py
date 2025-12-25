import logging
from collections import deque
from pathlib import Path
from typing import Set

from .config import Config
from .downloader import Downloader
from .parser import Parser
from .utils import get_safe_path, is_valid_url, normalize_url

logger = logging.getLogger(__name__)

class Spider:
    def __init__(self, config: Config):
        self.config = config
        self.downloader = Downloader()
        self.parser = Parser()
        self.visited: Set[str] = set()
        self.queue = deque() # (url, depth)

    def crawl(self):
        """Start the crawling process."""
        start_url = self.config.url
        self.queue.append((start_url, 0))
        self.visited.add(start_url)
        
        logger.info(f"Starting crawl from {start_url} with depth {self.config.depth}")

        while self.queue:
            current_url, current_depth = self.queue.popleft()
            
            if current_depth > self.config.depth:
                continue
            
            logger.info(f"Processing ({current_depth}): {current_url}")
            
            # Fetch content
            response = self.downloader.fetch(current_url)
            if not response:
                continue
                
            # Determine save path
            save_path = get_safe_path(self.config.output_dir, current_url)
            
            content_to_save = response.content
            
            # If HTML, rewrite links before saving
            content_type = response.headers.get('Content-Type', '')
            if 'text/html' in content_type:
                # Rewrite links
                # We pass get_safe_path but partially applied with output_dir is implicit logic, 
                # but parser needs (base_dir, url) -> path.
                # We can use a lambda.
                path_resolver = lambda base, url: get_safe_path(base, url)
                
                rewritten_html = self.parser.rewrite_links(
                    response.text, 
                    current_url, 
                    path_resolver
                )
                content_to_save = rewritten_html.encode('utf-8') # Re-encode to bytes
                
                # Extract links for crawling (on original text or rewritten? Original is safer for crawling logic)
                links = self.parser.extract_links(response.text, current_url)
                
                for link in links:
                    if link not in self.visited and is_valid_url(link):
                         if self._should_follow(current_url, link):
                             self.visited.add(link)
                             self.queue.append((link, current_depth + 1))
            
            self.downloader.save_content(content_to_save, save_path)

    def _should_follow(self, base_url: str, target_url: str) -> bool:
        """Decide if we should follow the link."""
        from urllib.parse import urlparse
        base_domain = urlparse(base_url).netloc
        target_domain = urlparse(target_url).netloc
        return base_domain == target_domain
