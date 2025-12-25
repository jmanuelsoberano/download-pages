import re
from urllib.parse import urlparse, urljoin
from pathlib import Path
import hashlib

def normalize_url(base_url: str, link: str) -> str:
    """Normalize a link relative to a base URL."""
    return urljoin(base_url, link)

def is_valid_url(url: str) -> bool:
    """Check if the URL is valid and has a scheme."""
    parsed = urlparse(url)
    return bool(parsed.netloc) and bool(parsed.scheme)

def get_filename_from_url(url: str) -> str:
    """Generate a filename from a URL."""
    parsed = urlparse(url)
    path = parsed.path.strip("/")
    if not path:
        return "index.html"
    
    # Replace non-alphanumeric characters (except dot) with underscores
    filename = re.sub(r'[^a-zA-Z0-9\.]', '_', path)
    
    if not filename.endswith('.html') and not filename.endswith('.htm'):
        filename += ".html"
        
    return filename

def get_safe_path(base_dir: Path, url: str) -> Path:
    """
    Generate a safe file path within the base directory for the given URL.
    This uses a hash for the filename to avoid length/character issues, 
    but keeps the extension.
    """
    parsed = urlparse(url)
    path = parsed.path
    
    # Extract extension
    ext = Path(path).suffix
    if not ext:
        if path.endswith('/') or not path:
            ext = ".html" 
        else:
             # Try to guess or default to html for pages
             ext = ".html"
    
    # Hash the full URL to ensure uniqueness
    url_hash = hashlib.md5(url.encode('utf-8')).hexdigest()
    
    return base_dir / (url_hash + ext)
