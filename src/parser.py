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
            
            # Helper to process tags
            def process_tag(tag, attr):
                url = tag.get(attr)
                if not url or url.startswith('#') or url.startswith('javascript:'):
                    return
                
                full_url = urljoin(current_url, url)
                # Resolve local path
                link_path = path_resolver_func(Path("."), full_url)
                
                try:
                    rel_path = os.path.relpath(link_path, target_path.parent)
                    rel_path = rel_path.replace(os.sep, '/')
                    tag[attr] = rel_path
                except ValueError:
                    pass

            # Rewrite <a> tags (href)
            for tag in soup.find_all('a', href=True):
                process_tag(tag, 'href')
                
            # Rewrite <img> and <script> (src)
            for tag in soup.find_all(['img', 'script'], src=True):
                process_tag(tag, 'src')
                
            # Rewrite <link> (href, usually stylesheets)
            for tag in soup.find_all('link', href=True):
                process_tag(tag, 'href')
                    
            return str(soup)
            
        except Exception as e:
            # If parsing fails, return original content
            return html_content
            
    def extract_assets(self, html_content: str, base_url: str) -> Set[str]:
        """Extract asset URLs (img, script, css) from HTML."""
        assets = set()
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Images and Scripts
            for tag in soup.find_all(['img', 'script'], src=True):
                url = tag.get('src')
                if url and not url.startswith('data:'):
                    assets.add(urljoin(base_url, url))
                    
            # Stylesheets
            for tag in soup.find_all('link', rel='stylesheet', href=True):
                assets.add(urljoin(base_url, tag.get('href')))
                
        except Exception:
            pass
        return assets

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
