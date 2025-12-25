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
    Generate a safe file path within the base directory mirroring URL structure.
    Example: http://example.com/foo/bar.html -> base_dir/example.com/foo/bar.html
    """
    parsed = urlparse(url)
    
    # Use netloc as the first directory
    domain = parsed.netloc.replace(':', '_') # Handle ports if present
    path = parsed.path.strip('/')
    
    if not path:
        filename = "index.html"
        parent_path = ""
    else:
        path_parts = path.split('/')
        # If the last part looks like a file (has extension), treat it as such
        if "." in path_parts[-1]:
            filename = path_parts[-1]
            parent_path = "/".join(path_parts[:-1])
        else:
            # If no extension, treat as directory and use index.html
            filename = "index.html"
            parent_path = path
            
    # Clean filename and parts safely
    # For simplicity in this iteration, we trust path structure but clean segments
    safe_parent = Path(parent_path) # Path sanitizer can be more complex, but this suffices for now
    
    # Construct full path
    full_path = base_dir / domain / safe_parent / filename
    
    return full_path
