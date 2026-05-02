import json

from report_writer import save_report_as_json


def test_save_report_as_json_creates_file(tmp_path):
    ip_data = {
        "ip": "203.0.113.10",
        "country": "Australia",
        "isp": "Example ISP",
    }

    report_path = save_report_as_json(ip_data, output_dir=str(tmp_path))

    assert report_path.exists()

    with report_path.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data["ip"] == "203.0.113.10"
    assert saved_data["country"] == "Australia"
