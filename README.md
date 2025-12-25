# Web Content Downloader

A powerful and configurable web content downloader in Python.

## Features
- Recursive downloading (Spider/Crawler)
- Configurable recursion depth
- Download assets/pages
- Robust error handling and retries
- Hash-based filenames to avoid conflicts

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the downloader from the command line:

```bash
python -m src.main <URL> [OPTIONS]
```

### Arguments
- `url`: The starting URL to download.
- `--depth`, `-d`: Depth of recursion (default: 1).
- `--output`, `-o`: Directory to save downloads (default: `./downloads`).
- `--verbose`, `-v`: Enable verbose logging.

### Example

Download a site with depth 2:

```bash
python -m src.main http://example.com --depth 2 --output ./my_downloads
```
