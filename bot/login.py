import asyncio
from playwright.async_api import async_playwright
import yaml

async def login():
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto("https://visa.vfsglobal.com/ind/en/nld/login")
        await page.fill("input[name='Email']", config["username"])
        await page.fill("input[name='Password']", config["password"])
        await page.click("button[type='submit']")

        await page.wait_for_selector("text=Schedule Appointment")
        print("Login successful")

        return page, browser
