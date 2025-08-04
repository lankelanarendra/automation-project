import requests
import pytest
from utils import config
from utils.logger import get_logger

log = get_logger(__name__)

@pytest.fixture(scope="module")
def access_token():
    url = f"{config.BASE_API_URL}/v1/security/oauth2/token"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = {
        "grant_type": "client_credentials",
        "client_id": config.AMADEUS_API_KEY,
        "client_secret": config.AMADEUS_API_SECRET
    }

    response = requests.post(url, headers=headers, data=data)

    if response.status_code != 200:
        log.error(f"Token request failed! Status: {response.status_code}")
        log.error(f"Response: {response.text}")
    else:
        log.info("✅ Access token successfully fetched.")

    assert response.status_code == 200, f"❌ Token generation failed: {response.text}"
    return response.json()["access_token"]

def test_search_flights_api(access_token):
    headers = {"Authorization": f"Bearer {access_token}"}
    params = {
        "originLocationCode": "DEL",
        "destinationLocationCode": "BKK",
        "departureDate": "2025-09-15",
        "adults": 1
    }
    url = f"{config.BASE_API_URL}/v2/shopping/flight-offers"

    log.info("🔎 Sending flight search request...")
    response = requests.get(url, headers=headers, params=params)

    log.info(f"Status Code: {response.status_code}")
    log.debug(f"Response JSON: {response.json()}")

    assert response.status_code == 200, f"❌ Flight search failed: {response.text}"
    assert "data" in response.json()
    log.info("✅ Flight search API test passed.")
