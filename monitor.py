from playwright.sync_api import sync_playwright

def check_website(url):
    with sync_playwright() as p:
        # Set headless=False to watch it, or headless=True to run in background
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print(f"Opening {url}...")
        page.goto(url, wait_until="domcontentloaded", timeout=15000)
        
        title = page.title()
        print(f"Page Title: {title}")
        
        # Safely check for an H1 tag with a 5-second limit
        h1 = page.locator("h1").first
        if h1.count() > 0:
            print(f"Main Heading: {h1.inner_text(timeout=5000)}")
        else:
            print("No <h1> heading found on this page.")
            
        page.screenshot(path="snapshot.png")
        print("Saved snapshot.png!")
        
        browser.close()

if __name__ == "__main__":
    check_website("https://overseasitsolution.com/")
