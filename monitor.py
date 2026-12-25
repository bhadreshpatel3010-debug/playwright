import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def check_website(url: str, screenshot_path: str = "snapshot.png") -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            print(f"Opening {url}...")
            page.goto(url, wait_until="domcontentloaded", timeout=15000)

            title = page.title()
            print(f"Page Title: {title}")

            h1 = page.locator("h1").first
            if h1.count() > 0:
                print(f"Main Heading: {h1.inner_text(timeout=5000)}")
            else:
                print("No <h1> heading found on this page.")

            output_path = Path(screenshot_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(output_path), full_page=True)
            print(f"Saved {output_path}!")
        finally:
            browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Monitor a website with Playwright.")
    parser.add_argument(
        "url",
        nargs="?",
        default="https://xyz.com/",
        help="Website URL to open.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="snapshot.png",
        help="Screenshot output path (default: snapshot.png).",
    )
    args = parser.parse_args()
    check_website(args.url, args.output)


if __name__ == "__main__":
    main()
