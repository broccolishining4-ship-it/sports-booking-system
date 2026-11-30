from datetime import date, timedelta
from playwright.sync_api import sync_playwright

def test_booking_conflict_ui():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto('http://127.0.0.1:8000/ui/')

            test_date = (date.today() + timedelta(days=30)).isoformat()

            bookings = page.request.get('http://127.0.0.1:8000/bookings').json()['data']

            for booking in bookings:
                if(booking['booking_date'] == test_date and booking['venue_id'] == 1):
                    page.request.delete(f'http://127.0.0.1:8000/bookings/{booking['id']}')

            page.locator('#userId').fill('1001')
            page.locator('#venueId').select_option('1')
            page.locator('#bookingDate').fill(test_date)
            page.locator('#startTime').fill('14:00')
            page.locator('#endTime').fill('15:00')

            page.get_by_role('button',name='提交预约').click()
            page.get_by_text('预约成功！').wait_for()

            page.locator('#startTime').fill('14:30')
            page.locator('#endTime').fill('15:30')

            page.get_by_role('button', name='提交预约').click()

            page.get_by_text('该时间段已被预约').wait_for()

        finally:
            browser.close()