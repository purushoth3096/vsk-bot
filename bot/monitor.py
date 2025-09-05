import asyncio

async def monitor_slots(page):
    print("Monitoring slots...")
    await page.goto("https://visa.vfsglobal.com/appointment/schedule")

    try:
        if await page.is_visible("text=No appointment slots"):
            print("No slots available")
        else:
            print("Slot found! Trigger booking...")
            await page.click("css=div.slot-available")
            await page.click("button[type='submit']")
    except Exception as e:
        print(f"Error checking slots: {e}")
