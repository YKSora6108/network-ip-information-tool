import csv
import json

from report_writer import (
    list_json_reports,
    load_json_report,
    save_report_as_csv,
    save_report_as_json,
)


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


def test_save_report_as_csv_creates_file(tmp_path):
    ip_data = {
        "ip": "203.0.113.10",
        "country": "Australia",
        "isp": "Example ISP",
    }

    report_path = save_report_as_csv(ip_data, output_dir=str(tmp_path))

    assert report_path.exists()

    with report_path.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert rows[0]["ip"] == "203.0.113.10"
    assert rows[0]["country"] == "Australia"


def test_list_json_reports_returns_saved_reports(tmp_path):
    ip_data = {
        "ip": "203.0.113.10",
        "country": "Australia",
    }

    save_report_as_json(ip_data, output_dir=str(tmp_path))

    reports = list_json_reports(output_dir=str(tmp_path))

    assert len(reports) == 1
    assert reports[0].suffix == ".json"


def test_load_json_report_returns_dictionary(tmp_path):
    ip_data = {
        "ip": "203.0.113.10",
        "country": "Australia",
    }

    report_path = save_report_as_json(ip_data, output_dir=str(tmp_path))
    loaded_data = load_json_report(report_path)

    assert loaded_data["ip"] == "203.0.113.10"
    assert loaded_data["country"] == "Australia"