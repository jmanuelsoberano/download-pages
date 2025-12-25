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
            # Strategy: Save everything flat with hashed names for safety in this version,
            # or try to respect path. The utils.get_safe_path does a mix.
            save_path = get_safe_path(self.config.output_dir, current_url)
            self.downloader.save_content(response.content, save_path)
            
            # Parse for more links if we haven't reached max depth
            if current_depth < self.config.depth:
                # We only parse HTML content
                content_type = response.headers.get('Content-Type', '')
                if 'text/html' in content_type:
                    links = self.parser.extract_links(response.text, current_url)
                    
                    for link in links:
                        if link not in self.visited and is_valid_url(link):
                             # Basic domain constraint can be added here if we want to stay within domain
                             # For now, let's assume we want to download strictly what links point to, 
                             # but usually people want to stay on the same domain.
                             # Let's add a loose constraints: same netloc?
                             # The prompt said "descargue todo su contenido (como una telaraña)". 
                             # Usually implies staying on the site.
                             # Let's check netloc.
                             
                             if self._should_follow(current_url, link):
                                 self.visited.add(link)
                                 self.queue.append((link, current_depth + 1))

    def _should_follow(self, base_url: str, target_url: str) -> bool:
        """Decide if we should follow the link."""
        from urllib.parse import urlparse
        base_domain = urlparse(base_url).netloc
        target_domain = urlparse(target_url).netloc
        return base_domain == target_domain
