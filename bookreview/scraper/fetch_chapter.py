from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

def fetch_and_screenshot(url):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.screenshot(path="chapter.png")
        content = page.content()
        browser.close()

    soup = BeautifulSoup(content, "html.parser")
    return soup.get_text(strip=True)