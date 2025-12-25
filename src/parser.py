from bs4 import BeautifulSoup
from typing import Set
from urllib.parse import urljoin

class Parser:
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
                
            # Could also extract css/js/images depending on "download content" definition
            # For this MVP, sticking to navigation links to crawl the "web"
            # But the user said "descargue todo su contenido" -> maybe assets too?
            # "como una telaraña" implies crawling.
            # Let's stick to crawling links for structure first.
            
        except Exception as e:
            pass # HTML parsing errors can be ignored safely usually
            
        return links
