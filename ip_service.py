"""
ip_service.py

This module handles communication with the IP information REST API.
It separates API logic from the main application so the code is easier
to test, maintain, and extend.
"""

from __future__ import annotations

from typing import Any, Dict
import requests


DEFAULT_API_URL = "https://ipapi.co/json/"


class IPServiceError(Exception):
    """Custom error used when IP information cannot be retrieved."""


def fetch_ip_information(api_url: str = DEFAULT_API_URL, timeout: int = 10) -> Dict[str, Any]:
    """
    Fetch public IP information from a REST API.

    Args:
        api_url: The API endpoint used to retrieve IP information.
        timeout: Maximum number of seconds to wait for a response.

    Returns:
        A dictionary containing IP information.

    Raises:
        IPServiceError: If the API request fails or returns invalid data.
    """
    try:
        response = requests.get(api_url, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as error:
        raise IPServiceError(f"Unable to retrieve IP information: {error}") from error

    try:
        data = response.json()
    except ValueError as error:
        raise IPServiceError("The API returned invalid JSON data.") from error

    if not isinstance(data, dict):
        raise IPServiceError("The API response format is invalid.")

    if data.get("error"):
        message = data.get("reason") or "The API returned an error."
        raise IPServiceError(message)

    return data


def normalise_ip_data(raw_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert API response data into a consistent structure used by the app.

    Args:
        raw_data: Raw dictionary returned by the API.

    Returns:
        A cleaned dictionary with predictable keys.
    """
    return {
        "ip": raw_data.get("ip", "Not available"),
        "version": raw_data.get("version", "Not available"),
        "city": raw_data.get("city", "Not available"),
        "region": raw_data.get("region", "Not available"),
        "country": raw_data.get("country_name", raw_data.get("country", "Not available")),
        "country_code": raw_data.get("country_code", "Not available"),
        "isp": raw_data.get("org", "Not available"),
        "asn": raw_data.get("asn", "Not available"),
        "timezone": raw_data.get("timezone", "Not available"),
        "latitude": raw_data.get("latitude", "Not available"),
        "longitude": raw_data.get("longitude", "Not available"),
    }
