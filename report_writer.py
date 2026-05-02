"""
report_writer.py

This module saves and reads IP information reports.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List
from datetime import datetime
import csv
import json


def save_report_as_json(ip_data: Dict[str, Any], output_dir: str = "reports") -> Path:
    report_dir = Path(output_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"ip_report_{timestamp}.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(ip_data, file, indent=4)

    return report_path


def save_report_as_csv(ip_data: Dict[str, Any], output_dir: str = "reports") -> Path:
    report_dir = Path(output_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"ip_report_{timestamp}.csv"

    with report_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(ip_data.keys()))
        writer.writeheader()
        writer.writerow(ip_data)

    return report_path


def list_json_reports(output_dir: str = "reports") -> List[Path]:
    report_dir = Path(output_dir)

    if not report_dir.exists():
        return []

    return sorted(report_dir.glob("*.json"), reverse=True)


def load_json_report(report_path: Path) -> Dict[str, Any]:
    with report_path.open("r", encoding="utf-8") as file:
        return json.load(file)