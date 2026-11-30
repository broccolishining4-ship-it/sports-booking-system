from playwright.sync_api import sync_playwright

def test_create_booking_ui():
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto('http://127.0.0.1:8000/ui/')

        page.locator('#userId').fill('1001')
        page.locator('#venueId').select_option('1')
        page.locator('#bookingDate').fill('2026-11-28')
        page.locator('#startTime').fill('14:00')
        page.locator('#endTime').fill('15:00')

        page.get_by_role('button', name='提交预约').click()

        page.get_by_text('预约成功！').wait_for()

        page.get_by_text('用户 ID：1001').wait_for()

        browser.close()