import argparse
import logging
import sys
from pathlib import Path

from .config import Config
from .core import Spider

def setup_logging(verbose: bool):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )

def main():
    parser = argparse.ArgumentParser(description="Web Content Downloader")
    parser.add_argument("url", help="The URL to start downloading from")
    parser.add_argument("--depth", "-d", type=int, default=1, help="Depth of recursion (default: 1)")
    parser.add_argument("--output", "-o", default="./downloads", help="Output directory (default: ./downloads)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose logging")
    
    args = parser.parse_args()
    
    setup_logging(args.verbose)
    
    try:
        config = Config(
            url=args.url,
            depth=args.depth,
            output_dir=Path(args.output)
        )
        
        spider = Spider(config)
        spider.crawl()
        
    except Exception as e:
        logging.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
