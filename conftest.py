# conftest.py

import pytest
from selenium import webdriver
from utils import config


@pytest.fixture(scope="function")
def browser():
    if config.DEFAULT_BROWSER == "chrome":
        driver = webdriver.Chrome()
    elif config.DEFAULT_BROWSER == "firefox":
        driver = webdriver.Firefox()
    else:
        raise Exception("Unsupported browser")

    driver.maximize_window()
    yield driver
    driver.quit()
