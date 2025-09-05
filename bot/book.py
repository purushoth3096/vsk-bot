async def book_slot(page):
    print("Booking slot...")
    await page.click("css=div.slot-available")
    await page.click("button[type='submit']")
    print("Slot booked successfully")
