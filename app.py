"""
app.py

Main entry point for the Network IP Information Tool.
"""

from __future__ import annotations

from formatter import format_ip_information
from ip_service import IPServiceError, fetch_ip_information, normalise_ip_data
from report_writer import (
    list_json_reports,
    load_json_report,
    save_report_as_csv,
    save_report_as_json,
)


def show_menu() -> None:
    print("\nNetwork IP Information Tool")
    print("1. Get current public IP information")
    print("2. View saved report history")
    print("3. Exit")


def run_ip_lookup() -> None:
    try:
        raw_data = fetch_ip_information()
        ip_data = normalise_ip_data(raw_data)
        formatted_report = format_ip_information(ip_data)

        print()
        print(formatted_report)

        json_path = save_report_as_json(ip_data)
        csv_path = save_report_as_csv(ip_data)

        print(f"\nJSON report saved to: {json_path}")
        print(f"CSV report saved to : {csv_path}")

    except IPServiceError as error:
        print(f"\nError: {error}")


def view_report_history() -> None:
    reports = list_json_reports()

    if not reports:
        print("\nNo saved reports found.")
        return

    print("\nSaved Report History")
    print("====================")

    for index, report_path in enumerate(reports, start=1):
        print(f"{index}. {report_path.name}")

    choice = input("\nChoose a report number to view, or press Enter to return: ").strip()

    if not choice:
        return

    if not choice.isdigit():
        print("Invalid input. Please enter a number.")
        return

    report_index = int(choice) - 1

    if report_index < 0 or report_index >= len(reports):
        print("Invalid report number.")
        return

    report_data = load_json_report(reports[report_index])
    print()
    print(format_ip_information(report_data))


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_ip_lookup()
        elif choice == "2":
            view_report_history()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()