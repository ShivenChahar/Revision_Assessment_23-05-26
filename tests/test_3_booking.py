from config.env import ConfigReader
from time import sleep
from pages.booking_pages import BookingPage


def test_booking_ixigo(setup_and_teardown):
    driver = setup_and_teardown

    bpp = BookingPage(driver)

    config = ConfigReader.read_config()
    env = config['qa']
    FIRST_NAME = env['first_name']
    LAST_NAME = env['last_name']

    sleep(3)
    bpp.flight_book_ticket()
    sleep(2)
    bpp.continue_book_ticket()
    sleep(2)
    bpp.click_title()
    sleep(2)
    bpp.click_mr()
    sleep(2)
    bpp.enter_first_name(FIRST_NAME)
    sleep(2)
    bpp.click_last_name()
    bpp.enter_last_name(LAST_NAME)
    sleep(2)
    bpp.continue_book_ticket()
    sleep(2)
    bpp.click__cancellation()
    sleep(2)
    bpp.continue_book_ticket()
    sleep(2)
    bpp.click_confirm_ticket()
    sleep(2)
    bpp.click_NO_thanks()
    sleep(10)
    bpp.click_skip_to_payment()