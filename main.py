import asyncio
from bot.login import login
from bot.monitor import monitor_slots

async def main():
    # Login and create session
    page, browser = await login()
    # Monitor for slots
    await monitor_slots(page)
    await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
