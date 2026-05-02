import pytest
import requests

from ip_service import IPServiceError, normalise_ip_data, fetch_ip_information


class MockResponse:
    def __init__(self, json_data, status_error=None):
        self._json_data = json_data
        self._status_error = status_error

    def raise_for_status(self):
        if self._status_error:
            raise self._status_error

    def json(self):
        return self._json_data


def test_normalise_ip_data_returns_expected_structure():
    raw_data = {
        "ip": "203.0.113.10",
        "version": "IPv4",
        "city": "Sydney",
        "region": "New South Wales",
        "country_name": "Australia",
        "country_code": "AU",
        "org": "Example ISP",
        "asn": "AS12345",
        "timezone": "Australia/Sydney",
        "latitude": -33.8688,
        "longitude": 151.2093,
    }

    result = normalise_ip_data(raw_data)

    assert result["ip"] == "203.0.113.10"
    assert result["isp"] == "Example ISP"
    assert result["country"] == "Australia"


def test_fetch_ip_information_success(monkeypatch):
    def mock_get(*args, **kwargs):
        return MockResponse({"ip": "203.0.113.10", "country_name": "Australia"})

    monkeypatch.setattr(requests, "get", mock_get)

    data = fetch_ip_information()

    assert data["ip"] == "203.0.113.10"


def test_fetch_ip_information_api_request_failure(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.RequestException("Network error")

    monkeypatch.setattr(requests, "get", mock_get)

    with pytest.raises(IPServiceError):
        fetch_ip_information()


def test_fetch_ip_information_api_error_response(monkeypatch):
    def mock_get(*args, **kwargs):
        return MockResponse({"error": True, "reason": "API limit reached"})

    monkeypatch.setattr(requests, "get", mock_get)

    with pytest.raises(IPServiceError, match="API limit reached"):
        fetch_ip_information()
