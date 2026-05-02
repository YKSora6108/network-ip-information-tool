"""
formatter.py

This module formats IP information for display.
Keeping formatting separate makes the program easier to test.
"""

from __future__ import annotations

from typing import Any, Dict


def format_ip_information(ip_data: Dict[str, Any]) -> str:
    """
    Format IP information into a readable text report.

    Args:
        ip_data: A dictionary containing normalised IP information.

    Returns:
        A formatted string suitable for terminal output.
    """
    lines = [
        "==============================",
        " Network IP Information Report",
        "==============================",
        f"Public IP Address : {ip_data.get('ip', 'Not available')}",
        f"IP Version        : {ip_data.get('version', 'Not available')}",
        f"ISP / Organisation: {ip_data.get('isp', 'Not available')}",
        f"ASN               : {ip_data.get('asn', 'Not available')}",
        f"Country           : {ip_data.get('country', 'Not available')}",
        f"Country Code      : {ip_data.get('country_code', 'Not available')}",
        f"Region            : {ip_data.get('region', 'Not available')}",
        f"City              : {ip_data.get('city', 'Not available')}",
        f"Timezone          : {ip_data.get('timezone', 'Not available')}",
        f"Latitude          : {ip_data.get('latitude', 'Not available')}",
        f"Longitude         : {ip_data.get('longitude', 'Not available')}",
        "==============================",
    ]

    return "\n".join(lines)
