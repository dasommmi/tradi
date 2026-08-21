import requests

from src.config.settings import (
    KIS_APP_KEY,
    KIS_APP_SECRET,
    KIS_MODE,
)


def get_base_url() -> str:
    if KIS_MODE == "mock":
        return "https://openapivts.koreainvestment.com:29443"

    return "https://openapi.koreainvestment.com:9443"


def get_access_token() -> str:
    url = f"{get_base_url()}/oauth2/tokenP"

    headers = {
        "content-type": "application/json",
    }

    body = {
        "grant_type": "client_credentials",
        "appkey": KIS_APP_KEY,
        "appsecret": KIS_APP_SECRET,
    }

    response = requests.post(
        url,
        headers=headers,
        json=body,
        timeout=10,
    )

    if response.status_code != 200:
        print("KIS API token request failed")
        print("status:", response.status_code)
        print("response:", response.text)

    response.raise_for_status()

    return response.json()["access_token"]
