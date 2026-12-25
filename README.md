# Playwright Website Monitor

A small Python script that opens a website with Playwright, prints the page title and first `<h1>` heading, and saves a full-page screenshot.

## Requirements

- Python 3.9 or newer
- Playwright for Python

## Setup

```powershell
python -m pip install playwright
python -m playwright install chromium
```

## Usage

Run with the default URL:

```powershell
python monitor.py
```

Monitor another URL:

```powershell
python monitor.py "https://example.com"
```

Choose a screenshot location:

```powershell
python monitor.py "https://example.com" --output "screenshots/example.png"
```

By default, the script creates `snapshot.png` in the project directory.
