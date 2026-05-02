from formatter import format_ip_information


def test_format_ip_information_contains_expected_fields():
    ip_data = {
        "ip": "203.0.113.10",
        "version": "IPv4",
        "isp": "Example ISP",
        "asn": "AS12345",
        "country": "Australia",
        "country_code": "AU",
        "region": "New South Wales",
        "city": "Sydney",
        "timezone": "Australia/Sydney",
        "latitude": -33.8688,
        "longitude": 151.2093,
    }

    output = format_ip_information(ip_data)

    assert "Network IP Information Report" in output
    assert "203.0.113.10" in output
    assert "Example ISP" in output
    assert "Australia" in output


def test_format_ip_information_handles_missing_fields():
    output = format_ip_information({})

    assert "Not available" in output
    assert "Public IP Address" in output
