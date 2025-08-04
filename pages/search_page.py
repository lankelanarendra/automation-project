# pages/search_page.py

from selenium.webdriver.common.by import By

class SearchPage:
    def __init__(self, driver):
        self.driver = driver
        self.from_input = (By.XPATH, "//input[@name='from']")
        self.to_input = (By.XPATH, "//input[@name='to']")
        self.departure_input = (By.XPATH, "//input[@id='departure']")
        self.search_button = (By.XPATH, "//button[@id='flights-search']")

    def open(self):
        self.driver.get("https://phptravels.net")

    def search_flights(self, from_city, to_city):
        self.driver.find_element(*self.from_input).send_keys(from_city)
        self.driver.find_element(*self.to_input).send_keys(to_city)
        self.driver.find_element(*self.departure_input).click()
        self.driver.find_element(*self.search_button).click()
