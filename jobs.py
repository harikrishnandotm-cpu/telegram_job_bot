from playwright.sync_api import sync_playwright
import requests
import os

TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

URL = "https://www.naukri.com/playwright-jobs-in-chennai"

jobs_data = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto(URL, timeout=60000)
    page.wait_for_timeout(5000)

    jobs = page.locator(".srp-jobtuple-wrapper")
    count = jobs.count()

    for i in range(min(count, 10)):
        text = jobs.nth(i).inner_text()
        jobs_data.append(text)

    browser.close()

message = "\n\n".join(jobs_data[:5])

requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    data={
        "chat_id": CHAT_ID,
        "text": message[:4000]
    }
)

print("Telegram message sent")
