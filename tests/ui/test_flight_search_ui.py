# tests/ui/test_flight_search_ui.py

from pages.search_page import SearchPage

def test_flight_search_ui(browser):
    search_page = SearchPage(browser)
    search_page.open()
    search_page.search_flights("Delhi", "New York")

    assert "flights" in browser.current_url
