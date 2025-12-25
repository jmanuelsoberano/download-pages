from bs4 import BeautifulSoup
from typing import Set
from urllib.parse import urljoin
import os

class Parser:
    def rewrite_links(self, html_content: str, current_url: str, path_resolver_func) -> str:
        """
        Rewrite links in the HTML content to point to local relative paths.
        
        :param html_content: Original HTML content.
        :param current_url: The URL of the page being processed.
        :param path_resolver_func: A function that takes (base_dir, url) and returns the absolute local Path.
        """
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            target_path = path_resolver_func(Path("."), current_url) # Get "virtual" local path relative to root
            
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']
                if href.startswith('#') or href.startswith('javascript:'):
                    continue
                
                full_url = urljoin(current_url, href)
                
                # Resolve the local path for the target URL
                link_path = path_resolver_func(Path("."), full_url)
                
                # Calculate relative path from current page to target page
                # target_path.parent is the directory containing the current page
                try:
                    rel_path = os.path.relpath(link_path, target_path.parent)
                    # Force forward slashes for HTML links
                    rel_path = rel_path.replace(os.sep, '/')
                    # Update href
                    a_tag['href'] = rel_path
                except ValueError:
                    pass # Keep original if relpath fails (e.g. different drives on Windows, unlikely here)
                    
            return str(soup)
            
        except Exception as e:
            # If parsing fails, return original content
            return html_content
            
    def extract_links(self, html_content: str, base_url: str) -> Set[str]:
        """Extract all valid links from HTML content."""
        links = set()
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']
                # Skip in-page anchors and javascript
                if href.startswith('#') or href.startswith('javascript:'):
                    continue
                
                full_url = urljoin(base_url, href)
                links.add(full_url)
        except Exception:
            pass
        return links
