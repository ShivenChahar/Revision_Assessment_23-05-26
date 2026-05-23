from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class BookingPage(BasePage):

    ticket_book = (By.XPATH, '(//button[. = "Book"])[1]')
    continue_click = (By.XPATH, '//button[contains(. ,  "Continue")]')
    title_click = (By.XPATH, '(//input[@autocomplete="new-password"])[1]')
    click_Mr_title = (By.XPATH, '//p[contains(@class , "body-md text-primary hover:bg-neut")][1]')

    first_name = (By.XPATH, '(//input[@autocomplete="new-password"])[2]')
    last_name = (By.XPATH, '(//input[@autocomplete="new-password"])[3]')

    free_cancellation = (By.XPATH, '//input[@id="standalone-none-fareType"]')
    confirm_ticket = (By.XPATH, '//button[. = "Confirm"]')
    No_thanks = (By.XPATH, '//button[. = "No, Thanks"]')
    skip_to_paymet = (By.XPATH, '//button[. = "Skip to payment"]')


    def __init__(self, driver):
        super().__init__(driver)

    def flight_book_ticket(self):
        self.click(self.ticket_book)

    def continue_book_ticket(self):
        self.click(self.continue_click)

    def click_title(self):
        self.click(self.title_click)

    def click_mr(self):
        self.click(self.click_Mr_title)

    def enter_first_name(self, first_name):
        self.enter_text(self.first_name, first_name)

    def click_last_name(self):
        self.click(self.last_name)

    def enter_last_name(self, last_name):
        self.enter_text(self.last_name, last_name)

    def click__cancellation(self):
        self.click(self.free_cancellation)

    def click_confirm_ticket(self):
        self.click(self.confirm_ticket)

    def click_NO_thanks(self):
        self.click(self.No_thanks)

    def click_skip_to_payment(self):
        self.click(self.skip_to_paymet)


