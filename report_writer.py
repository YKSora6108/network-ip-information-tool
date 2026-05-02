"""
report_writer.py

This module saves IP information reports to files.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict
from datetime import datetime
import json


def save_report_as_json(ip_data: Dict[str, Any], output_dir: str = "reports") -> Path:
    """
    Save IP information into a JSON report file.

    Args:
        ip_data: The IP data to save.
        output_dir: Folder where the report will be stored.

    Returns:
        Path to the saved JSON file.
    """
    report_dir = Path(output_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = report_dir / f"ip_report_{timestamp}.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(ip_data, file, indent=4)

    return report_path
